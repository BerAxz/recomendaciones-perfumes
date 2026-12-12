"""Preparación común y minería de notas de RandomParfums."""
import re
import unicodedata
from pathlib import Path
from time import perf_counter

import pandas as pd
from mlxtend.frequent_patterns import association_rules, fpgrowth
from mlxtend.preprocessing import TransactionEncoder

RAIZ = Path(__file__).resolve().parents[1]
ETAPAS = ["Top", "Middle", "Base"]
GENEROS = {"men": "hombre", "women": "mujer", "unisex": "unisex"}
AUSENTES = {"", "na", "n a", "nan", "none", "null", "unknown", "not available"}
CONFIG = {"A": (.01, .30), "B": (.02, .50), "C": (.05, .70)}


# Adaptación de normalizar y separar del notebook de viabilidad.
def normalizar(valor):
    if pd.isna(valor):
        return ""
    texto = unicodedata.normalize("NFKD", str(valor).strip())
    texto = "".join(c for c in texto if not unicodedata.combining(c)).casefold()
    return re.sub(r"[^a-z0-9]+", " ", texto).strip()


def separar(valor):
    return frozenset(n for parte in re.split(r"[,;|\n]+", str(valor))
                     if (n := normalizar(parte)) not in AUSENTES)


def cargar():
    return pd.read_csv(RAIZ / "data/fragrances_clean.csv", sep=";", encoding="cp1252",
                       dtype=str, keep_default_na=False)


def preparar(datos):
    tabla = datos.copy()
    tabla.index.name = "ID"
    tabla["url"] = tabla.url.str.strip()
    tabla["genero"] = tabla.Gender.str.strip().str.lower().map(GENEROS)
    tabla["nombre"] = tabla.Perfume.str.replace("-", " ").str.title()
    pasos = {"Original": len(tabla)}
    tabla = tabla[tabla.url.ne("") & tabla.Perfume.str.strip().ne("")].copy()
    pasos["Con URL y nombre"] = len(tabla)
    for etapa in ETAPAS:
        tabla[etapa] = tabla[etapa].map(separar)
    tabla["notas"] = [a | b | c for a, b, c in tabla[ETAPAS].itertuples(index=False)]
    tabla["cantidad"] = tabla.notas.map(len)
    pasos["Notas normalizadas y únicas"] = len(tabla)
    tabla = (tabla.sort_values("cantidad", ascending=False, kind="stable")
             .drop_duplicates("url").sort_index())
    pasos["Una ficha por URL"] = len(tabla)
    tabla = tabla[tabla.cantidad > 0]
    pasos["Con notas"] = len(tabla)
    return tabla, pd.Series(pasos, name="Filas")


def codificar(tabla):
    encoder = TransactionEncoder()
    matriz = encoder.fit_transform(tabla.notas.tolist(), sparse=True)
    frecuentes = matriz.getnnz(axis=0) >= min(s for s, _ in CONFIG.values()) * len(tabla)
    columnas = pd.Index(encoder.columns_)[frecuentes]
    return pd.DataFrame(matriz[:, frecuentes].toarray(), columns=columnas, index=tabla.index)


def experimentar(matriz, clave):
    soporte, confianza = CONFIG[clave]
    inicio = perf_counter()
    conjuntos = fpgrowth(matriz, min_support=soporte, use_colnames=True, max_len=3)
    reglas = association_rules(conjuntos, metric="confidence",
                               min_threshold=confianza)
    segundos = perf_counter() - inicio
    reglas = reglas[["antecedents", "consequents", "support", "confidence", "lift"]].copy()
    reglas.columns = ["antecedente", "consecuente", "soporte", "confianza", "lift"]
    reglas = reglas.astype({c: float for c in ["soporte", "confianza", "lift"]})
    reglas["perfumes"] = (reglas.soporte * len(matriz)).round().astype(int)
    resumen = dict(config=clave, soporte_min=soporte, confianza_min=confianza,
                   conjuntos=len(conjuntos), reglas=len(reglas),
                   positivas=(reglas.lift > 1).sum(), segundos=segundos)
    for campo in ["soporte", "confianza", "lift"]:
        resumen[campo + "_media"] = reglas[campo].mean()
        resumen[campo + "_mediana"] = reglas[campo].median()
    return resumen, reglas


def texto(notas):
    return ", ".join(sorted(notas))
