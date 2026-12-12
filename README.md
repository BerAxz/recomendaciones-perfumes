# RandomParfums

**Luis Jaramillo y Bastian Almonacid** · Minería de datos · Reglas de asociación

¿Cómo explorar otras fragancias a partir de una conocida? El objetivo es descubrir qué notas aparecen juntas con una frecuencia superior a la esperada y usar esas relaciones para proponer hasta cinco perfumes. Un consumidor puede explorar alternativas y un vendedor puede explicar qué combinación justifica cada sugerencia.

## Reproducir el proyecto

Se probó con **Python 3.12** en Linux. Desde una terminal con Git y Python instalados, si todavía no tienes el proyecto, ejecuta lo siguiente.

```bash
git clone --branch feat/entrega-final https://github.com/BerAxz/recomendaciones-perfumes.git
cd recomendaciones-perfumes
```

Desde la raíz del repositorio crea un entorno nuevo. En Windows usa `py -3.12 -m venv .venv` y activa con `.venv\Scripts\Activate.ps1` en PowerShell.

```bash
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m pip check
jupyter notebook
```

Usa el kernel del entorno creado y ejecuta todas las celdas en este orden.

1. [Análisis exploratorio](notebooks/01_analisis_exploratorio.ipynb) revisa calidad, distribución y cobertura.
2. [Experimento](notebooks/02_reglas_asociacion.ipynb) estima las reglas con FP-Growth, compara configuraciones y verifica cinco reglas por conteo.
3. [Recomendador](notebooks/03_recomendador.ipynb) recalcula B, permite buscar por nombre y elegir el ID y el filtro en **Tu consulta**. Incluye ejemplos y pruebas.
4. [Antecedente de viabilidad](notebooks/analisis_viabilidad_recomendador_perfumes.ipynb) conserva el modelo independiente de TF-IDF y coseno con 75 % notas, 20 % acordes y 5 % perfumistas. Su filtro masculino o femenino también admite unisex.

También puedes regenerar las salidas desde la raíz en Bash. Se sobrescriben las salidas de los notebooks y las tablas y figuras derivadas. Los tiempos varían según el equipo.

```bash
jupyter nbconvert --execute --inplace --ExecutePreprocessor.timeout=180 notebooks/*.ipynb
```

## Datos y trazabilidad

El [archivo local](data/fragrances_clean.csv), incorporado en el commit `3beaeab`, coincide byte por byte con [fragrances_clean.csv de FragRec](https://github.com/prthm-rt/FragRec/blob/cd88bde606354939d09bb510606a99ae4804a00c/fragrances_clean.csv). El 12 de diciembre de 2026 verificamos el SHA-256 de ambos archivos y el identificador Git del contenido. Para repetir la comparación en Linux desde la raíz se puede usar lo siguiente.

```bash
sha256sum data/fragrances_clean.csv
curl -fsSL https://raw.githubusercontent.com/prthm-rt/FragRec/cd88bde606354939d09bb510606a99ae4804a00c/fragrances_clean.csv | sha256sum
```

SHA-256 común `d6a3a90ed1af106766274d23e1a2833ba03156536d203891e98b1bb4eeaa4cdb`. El conteo directo da **24.063 filas y 18 columnas**, aunque el [README externo](https://github.com/prthm-rt/FragRec/tree/cd88bde606354939d09bb510606a99ae4804a00c) menciona 24.119. Las URL apuntan a Fragrantica. La coincidencia acredita una copia idéntica, sin establecer quién recopiló los datos, cómo ni cuándo. No identificamos licencia explícita del CSV en FragRec. Conservamos el archivo ya versionado sin cambios y no asumimos permisos adicionales de redistribución.

La propuesta inicial consideraba [Google Shopping](https://www.kaggle.com/datasets/amulyas/google-shopping-dataset) por sus campos comerciales. La pregunta requiere notas desglosadas por perfume. El catálogo elegido ya aporta las tres etapas sin depender de inferencias a partir de títulos de productos.

El CSV usa punto y coma y se lee como Windows-1252, compatible con los signos tipográficos observados. La codificación de origen no está declarada. Se conserva el texto, incluida la coma decimal en la valoración.

| Campos | Interpretación y uso |
|---|---|
| url, Perfume, Brand, Country | Ficha, nombre, marca y país registrado. La URL identifica el producto. |
| Gender | Público de la ficha, usado como filtro. |
| Top, Middle, Base | Notas de salida, corazón y fondo separadas por comas. |
| mainaccord1 a mainaccord5 | Impresiones aromáticas ordenadas. El EDA analiza la primera. |
| Rating Value, Rating Count, Year, Perfumer1, Perfumer2 | Valoración, número de votos, año y perfumistas. Se conservan para describir la calidad. |

## Exploración y transformación

Hay 11.376 fichas femeninas, 7.698 unisex y 4.989 masculinas, repartidas entre 1.060 marcas. Faltan 2.037 años y hay 12.320 valores `unknown` en el primer perfumista. Las tres etapas contienen notas utilizables en todas las fichas. Hay 217 repeticiones adicionales de marca y nombre pero ninguna de URL ni de fila completa. Se conservan posibles ediciones distintas.

![Frecuencias, tamaño de las transacciones y primer acorde](results/perfil.png)

La [preparación compartida](src/perfumes.py) adapta la normalización original. Filtra fichas sin nombre o URL, unifica mayúsculas, acentos y puntuación, descarta marcadores de ausencia y mantiene ítems compuestos como white musk. Une las etapas sin ponderarlas. Ante URL repetida prioriza más notas únicas y luego el orden original. Excluye conjuntos vacíos. Cada paso conserva **24.063 filas**. El ID es la posición desde cero en el CSV.

Las 238.357 presencias por etapa se reducen a 236.985 presencias únicas por perfume. Hay 1.668 notas distintas y una mediana de nueve por ficha. Musk aparece en 10.951 perfumes y coincide con bergamot en 4.455. Para distinguir popularidad de asociación necesitamos comparar la confianza con la frecuencia habitual del consecuente.

Cada perfume es una transacción binaria de notas. Excluimos marca y autoría para evitar reglas comerciales, valoración porque refleja opiniones y acordes porque resumen el perfil. TransactionEncoder genera una matriz dispersa. Solo 160 notas alcanzan el soporte mínimo global de 1 %. Ningún conjunto que incluya otra nota puede alcanzarlo. La matriz reducida ocupa 3.850.080 bytes en booleanos densos y conserva todas las filas.

## Experimento y decisión

FP-Growth de mlxtend busca conjuntos de hasta tres notas en la misma matriz. El límite facilita explicar los resultados y excluye relaciones más largas. El soporte mide presencia conjunta, la confianza mide presencia del consecuente dado el antecedente y el lift divide la confianza por la frecuencia global del consecuente. La cobertura cuenta fichas con al menos un antecedente aplicable antes del filtro.

| Variante | Mínimos soporte / confianza | Conjuntos | Reglas | Lift > 1 | Soporte mediano | Confianza mediana | Lift mediano | Cobertura |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| A flexible | 1 % / 30 % | 2.038 | 2.619 | 2.540 | 1,55 % | 44,91 % | 1,392 | 99,81 % |
| B intermedia | 2 % / 50 % | 688 | 266 | 266 | 2,80 % | 56,51 % | 1,480 | 95,59 % |
| C restrictiva | 5 % / 70 % | 145 | 0 | 0 | — | — | — | 0 % |

La [tabla completa](results/comparacion.csv) incluye medias y tiempos. Las métricas de C quedan indefinidas porque no hay reglas. [Gráfico comparativo](results/comparacion.png).

**Elegimos B**. Frente a A pierde unos 4,22 puntos de cobertura pero exige al menos 482 perfumes por combinación y aumenta la confianza mediana. Todas las reglas tienen asociación positiva. En A, azafrán y sándalo → oud alcanza lift 7,53 con solo 245 fichas. C impide recomendar. En B, de 922 perfumes con rosa e ylang-ylang, 647 incluyen jazmín, un 70,17 % frente al 31,89 % del catálogo. Su soporte es 2,69 % y su lift 2,20.

## Cómo se recomienda

Se activan reglas cuyo antecedente está íntegramente en el origen. Cada candidato debe contener antecedente y consecuente. Puede así compartir una combinación o incorporar una nota asociada. Se excluye el ID original y se filtra por hombre, mujer, unisex o todos con coincidencia exacta. Se toma la mayor puntuación **confianza × lift** para evitar sumar reglas solapadas. A igualdad de puntuación se prioriza la mayor fracción de notas compartidas sobre la unión y luego el menor ID. Se conserva un resultado por marca y nombre. Si falta evidencia, el notebook lo indica.

| ID y perfume de origen | Filtro | Primer resultado | Regla determinante |
|---|---|---|---|
| 3 · Pride Edition Man | hombre | Defy de Calvin Klein | amber, lavender → bergamot |
| 12 · Cherry Lady | mujer | Layali Rouge de Swiss Arabian | peach, sandalwood → rose |
| 14 · Erba Oud | unisex | Dubai Indigo de Bond No. 9 | bergamot, peach → jasmine |

[Ejemplos completos](results/ejemplos.csv) · [Reglas seleccionadas](results/reglas_B.csv)

## Conclusiones y límites

El catálogo permite explicar sugerencias mediante combinaciones respaldadas por cientos de fichas. Las ocho notas distintas que aparecen como consecuentes en B limitan la diversidad. El predominio de algunas marcas y públicos, las fichas extensas, los posibles sinónimos y las diferencias entre ediciones pueden sesgar los patrones. Se pierde el orden de evaporación y se desconocen las concentraciones. El experimento describe coapariciones en el mismo catálogo. No establece causalidad ni mide la satisfacción de consumidores.

[Guion de presentación](docs/GUIÓN_VIDEO.md) · [Revisión de entrega](docs/CHECKLIST_ENTREGA.md)
