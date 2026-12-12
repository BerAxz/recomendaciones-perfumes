# Lista de entrega · RandomParfums

La pauta señala el lunes 16 de noviembre de 2026. Esa fecha ya pasó. Confirmar con el docente el canal y el plazo vigente antes de enviar.

| Requisito | Estado | Archivo o ubicación | Evidencia | Acción pendiente |
|---|---|---|---|---|
| Identificación y técnica asignada | Cumplido | [README](../README.md) | Luis Jaramillo, Bastian Almonacid y reglas de asociación | Ninguna |
| Obtención y procedencia | Cumplido con limitación | [CSV](../data/fragrances_clean.csv) y README | SHA-256 idéntico a FragRec, 24.063 × 18 | Licencia y recopilador original sin confirmar |
| Exploración y calidad | Cumplido | [01](../notebooks/01_analisis_exploratorio.ipynb) | Tipos, ausencias, duplicados, marcas, géneros y etapas | Ninguna |
| Patrones relevantes | Cumplido | 01 y [perfil](../results/perfil.png) | 4.455 fichas con bergamota y almizcle | Ninguna |
| Justificar limpieza, variables y transformación | Cumplido | 01 y [código](../src/perfumes.py) | 236.985 presencias únicas en 24.063 transacciones | Ninguna |
| Comparar soporte y confianza | Cumplido | [02](../notebooks/02_reglas_asociacion.ipynb) | Tres configuraciones con las mismas filas y máximo de tres ítems | Ninguna |
| Reportar métricas y cantidad de reglas | Cumplido | [Comparación](../results/comparacion.csv) | Soporte, confianza, lift, cobertura, segundos y 2.619, 266 y 0 reglas | Ninguna |
| Justificar selección e interpretar | Cumplido | 02 y [reglas B](../results/reglas_B.csv) | Cobertura 95,59 %, 266 positivas y cinco conteos independientes | Ninguna |
| Demostración y pruebas | Cumplido | [03](../notebooks/03_recomendador.ipynb) y [ejemplos](../results/ejemplos.csv) | Cuatro filtros, exclusión, duplicados, entradas inválidas y falta de reglas | Ninguna |
| Datos, notebooks, instrucciones y resultados en GitHub | Preparado | Rama `feat/entrega-final`, README y [dependencias](../requirements.txt) | Ejecución completa en entorno limpio de Python 3.12 | Comprobar acceso del profesor al enlace de la rama |
| Video de hasta tres minutos | Pendiente | [Guion](GUIÓN_VIDEO.md) | Seis segmentos hasta 02:55 con vistas y narración | Grabar, revisar duración y audio |
| Envío en Campus Virtual | Pendiente | Campus Virtual | Enlace de GitHub y MP4 o enlace de YouTube | Confirmar recepción fuera del plazo, habilitar acceso al profesor y enviar ambos entregables |

La aplicación web es opcional y queda fuera del alcance.
