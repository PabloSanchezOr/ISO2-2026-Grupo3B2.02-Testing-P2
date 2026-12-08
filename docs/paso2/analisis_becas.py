"""Genera y comprueba los casos de prueba del Problema 2 (Tipologia de beca).

El resultado esperado sale de las reglas del enunciado y de las decisiones D-01 a D-07
del README de P2, no del codigo Java.  Uso:  python analisis_becas.py
"""
import csv
import itertools
import math
import os
import random

NOMBRES = ["notaMedia", "rentaFamiliar", "distanciaKm", "gradoDiscapacidad", "numeroHermanos"]
IAE, AMBIGUA, NPE = "IllegalArgumentException", "BecaAmbiguaException", "NullPointerException"

# Apartado 4: (valor, tecnicas, clase). CE = clases de equivalencia, VL = valores limite,
# CE-error = conjetura de errores.
VALIDOS = {
    "notaMedia": [
        ("0", "VL", "mínimo del rango"), ("3.0", "CE", "[0; 5)"), ("4.99", "VL", "justo bajo 5"),
        ("5.0", "VL", "límite 5"), ("6.49", "VL", "justo bajo 6,5"), ("6.5", "VL", "límite 6,5"),
        ("7.5", "CE", "[6,5; 8,4]"), ("8.4", "VL", "límite 8,4"),
        ("8.45", "CE, CE-error", "hueco (8,4; 8,5)"), ("8.5", "VL", "límite 8,5"),
        ("9.2", "CE", "[8,5; 10]"), ("10", "VL", "máximo del rango")],
    "rentaFamiliar": [
        ("0", "VL, CE-error", "mínimo / sin ingresos"), ("10000", "CE", "[0; 15000)"),
        ("14999.99", "VL", "justo bajo 15000"), ("15000", "VL", "límite 15000"),
        ("17000", "CE", "[15000; 20000)"), ("19999.99", "VL", "justo bajo 20000"),
        ("20000", "VL", "límite 20000"), ("25000", "CE", "[20000; 30000)"),
        ("29999.99", "VL", "justo bajo 30000"), ("30000", "VL", "límite 30000"),
        ("45000", "CE", "[30000; ∞)")],
    "distanciaKm": [
        ("0", "VL", "mínimo"), ("20", "CE", "[0; 50]"), ("49.99", "VL", "justo bajo 50"),
        ("50", "VL", "límite 50"), ("50.01", "VL", "justo sobre 50"), ("120", "CE", "(50; ∞)")],
    "gradoDiscapacidad": [
        ("0", "VL", "mínimo"), ("15", "CE", "[0; 33)"), ("32.99", "VL", "justo bajo 33"),
        ("33", "VL", "límite 33"), ("65", "CE", "[33; 100]"), ("100", "VL", "máximo")],
    "numeroHermanos": [
        ("0", "VL", "mínimo"), ("1", "CE", "[0; 2]"), ("2", "VL", "justo bajo 3"),
        ("3", "VL", "límite 3"), ("5", "CE", "[3; ∞)"),
        ("2147483647", "CE-error", "máximo de int")],
}
INVALIDOS = {
    "notaMedia": [("-0.01", "VL", "< 0"), ("10.01", "VL", "> 10"), ("NaN", "CE-error", "no es un número")],
    "rentaFamiliar": [("-0.01", "VL", "< 0"), ("NaN", "CE-error", "no es un número")],
    "distanciaKm": [("-0.01", "VL", "< 0"), ("NaN", "CE-error", "no es un número")],
    "gradoDiscapacidad": [("-0.01", "VL", "< 0"), ("100.01", "VL", "> 100"), ("NaN", "CE-error", "no es un número")],
    "numeroHermanos": [("-1", "VL", "< 0")],
}
# Valores usados como "relleno" cuando solo interesa una variable: no activan ninguna beca.
BASE = ["7.0", "45000", "20", "0", "0"]

# Apartado 5: conjunto de trabajo para la combinatoria (valores a ambos lados de cada limite).
TRABAJO = [
    ["4.99", "5.0", "6.5", "8.4", "8.45", "8.5"],
    ["14999.99", "15000", "19999.99", "20000", "29999.99", "30000"],
    ["50", "50.01"], ["32.99", "33"], ["2", "3"]]


def esperado(caso):
    n, r, d, g, h = (float(x) for x in caso)
    if any(math.isnan(x) for x in (n, r, d, g)):
        return IAE  # D-01: dato imposible
    if n < 0 or n > 10 or r < 0 or d < 0 or g < 0 or g > 100 or h < 0:
        return IAE
    becas = []
    if n >= 8.5 and r < 30000:
        becas.append("EXCELENCIA")
    if 6.5 <= n <= 8.4 and r < 20000 and d > 50:
        becas.append("RESIDENCIA")
    if n >= 5 and r < 15000 and h >= 3:
        becas.append("FAMILIA_NUMEROSA")
    if g >= 33 and n >= 5:
        becas.append("INCLUSION")
    if len(becas) > 1:
        return AMBIGUA
    return becas[0] if becas else "SIN_BECA"


def fila(ident, caso):
    return [ident] + list(caso) + [esperado(caso)]


def each_use():
    columnas = [[v[0] for v in VALIDOS[n]] for n in NOMBRES]
    total = max(len(c) for c in columnas)
    casos = [[c[i % len(c)] for c in columnas] for i in range(total)]
    for i, nombre in enumerate(NOMBRES):  # un solo valor no valido por caso
        for valor, _, _ in INVALIDOS[nombre]:
            caso = list(BASE)
            caso[i] = valor
            casos.append(caso)
    return [fila(f"EU-{i:02d}", c) for i, c in enumerate(casos, 1)]


def pares_de(caso):
    return {((i, caso[i]), (j, caso[j])) for i, j in itertools.combinations(range(len(caso)), 2)}


def aetg(columnas, candidatos=50, semilla=2026):
    azar = random.Random(semilla)
    pendientes = set()
    for i, j in itertools.combinations(range(len(columnas)), 2):
        pendientes |= {((i, a), (j, b)) for a in columnas[i] for b in columnas[j]}
    total = len(pendientes)
    casos, nuevos = [], []
    while pendientes:
        mejor, mejor_n = None, -1
        cuenta = {}
        for par in sorted(pendientes):
            for fv in par:
                cuenta[fv] = cuenta.get(fv, 0) + 1
        maximo = max(cuenta.values())
        primeros = [fv for fv in cuenta if cuenta[fv] == maximo]
        for _ in range(candidatos):
            f, v = azar.choice(primeros)
            elegido = {f: v}
            orden = [k for k in range(len(columnas)) if k != f]
            azar.shuffle(orden)
            for k in orden:
                puntos = []
                for valor in columnas[k]:
                    puntos.append(sum(
                        1 for m, w in elegido.items()
                        if (((m, w), (k, valor)) if m < k else ((k, valor), (m, w))) in pendientes))
                tope = max(puntos)
                elegido[k] = azar.choice([val for val, p in zip(columnas[k], puntos) if p == tope])
            caso = [elegido[k] for k in range(len(columnas))]
            n = len(pares_de(caso) & pendientes)
            if n > mejor_n:
                mejor, mejor_n = caso, n
        pendientes -= pares_de(mejor)
        casos.append(mejor)
        nuevos.append(mejor_n)
    return casos, nuevos, total


# Apartado 8: cobertura de decisiones (nota, renta, distancia, discapacidad, hermanos).
DECISIONES = [
    ["-0.01", "45000", "20", "0", "0"], ["7.0", "-0.01", "20", "0", "0"],
    ["7.0", "45000", "-0.01", "0", "0"], ["7.0", "45000", "20", "100.01", "0"],
    ["7.0", "45000", "20", "0", "-1"], ["9.0", "22000", "15", "0", "1"],
    ["7.0", "18000", "60", "0", "0"], ["6.0", "10000", "10", "0", "3"],
    ["5.5", "40000", "10", "33", "0"], ["7.0", "45000", "20", "0", "0"],
    ["9.0", "10000", "10", "40", "1"]]

# Apartado 9: MC/DC. Cada decision: (nombre, condiciones, [(caso, valores de las condiciones)]).
MCDC = [
    ("V1: nota < 0 || nota > 10", ["nota<0", "nota>10"], [
        (["-0.01", "45000", "20", "0", "0"], "V-"), (["10.01", "45000", "20", "0", "0"], "FV"),
        (["7.0", "45000", "20", "0", "0"], "FF")]),
    ("V2: renta < 0", ["renta<0"], [
        (["7.0", "-0.01", "20", "0", "0"], "V"), (["7.0", "0", "20", "0", "0"], "F")]),
    ("V3: distancia < 0", ["distancia<0"], [
        (["7.0", "45000", "-0.01", "0", "0"], "V"), (["7.0", "45000", "0", "0", "0"], "F")]),
    ("V4: discapacidad < 0 || discapacidad > 100", ["disc<0", "disc>100"], [
        (["7.0", "45000", "20", "-0.01", "0"], "V-"), (["7.0", "45000", "20", "100.01", "0"], "FV"),
        (["7.0", "45000", "20", "0", "0"], "FF")]),
    ("V5: hermanos < 0", ["hermanos<0"], [
        (["7.0", "45000", "20", "0", "-1"], "V"), (["7.0", "45000", "20", "0", "0"], "F")]),
    ("D1 (Excelencia): nota >= 8.5 && renta < 30000", ["nota>=8.5", "renta<30000"], [
        (["8.5", "29999.99", "20", "0", "0"], "VV"), (["8.45", "29999.99", "20", "0", "0"], "F-"),
        (["8.5", "30000", "20", "0", "0"], "VF")]),
    ("D2 (Residencia): nota >= 6.5 && nota <= 8.4 && renta < 20000 && distancia > 50",
     ["nota>=6.5", "nota<=8.4", "renta<20000", "distancia>50"], [
         (["6.5", "19999.99", "50.01", "0", "0"], "VVVV"),
         (["6.49", "19999.99", "50.01", "0", "0"], "F---"),
         (["8.45", "19999.99", "50.01", "0", "0"], "VF--"),
         (["6.5", "20000", "50.01", "0", "0"], "VVF-"),
         (["6.5", "19999.99", "50", "0", "0"], "VVVF")]),
    ("D3 (Familia Numerosa): nota >= 5.0 && renta < 15000 && hermanos >= 3",
     ["nota>=5", "renta<15000", "hermanos>=3"], [
         (["5.0", "14999.99", "20", "0", "3"], "VVV"), (["4.99", "14999.99", "20", "0", "3"], "F--"),
         (["5.0", "15000", "20", "0", "3"], "VF-"), (["5.0", "14999.99", "20", "0", "2"], "VVF")]),
    ("D4 (Inclusión): discapacidad >= 33 && nota >= 5.0", ["disc>=33", "nota>=5"], [
        (["5.0", "45000", "20", "33", "0"], "VV"), (["5.0", "45000", "20", "32.99", "0"], "F-"),
        (["4.99", "45000", "20", "33", "0"], "VF")]),
    ("D5: elegibles.size() > 1", ["size>1"], [
        (["9.0", "10000", "10", "40", "1"], "V"), (["9.0", "22000", "15", "0", "1"], "F")]),
    ("D6: elegibles.isEmpty()", ["isEmpty"], [
        (["7.0", "45000", "20", "0", "0"], "V"), (["9.0", "22000", "15", "0", "1"], "F")]),
]


def combinatoria():
    return [fila(f"CB-{i:03d}", c) for i, c in enumerate(itertools.product(*TRABAJO), 1)]


def pairwise():
    columnas = [[v[0] for v in VALIDOS[n]] for n in NOMBRES]
    casos, nuevos, total = aetg(columnas)
    cubiertos = set().union(*(pares_de(c) for c in casos))
    assert len(cubiertos) == total == sum(
        len(a) * len(b) for a, b in itertools.combinations(columnas, 2))
    return [fila(f"PW-{i:03d}", c) for i, c in enumerate(casos, 1)], nuevos, total


def decisiones():
    return [fila(f"CD-{i:02d}", c) for i, c in enumerate(DECISIONES, 2)]  # CD-01 es el nulo


def mcdc():
    filas, bloques, i = [], [], 2  # MC-01 es el nulo
    for nombre, condiciones, casos in MCDC:
        bloque = []
        for caso, valores in casos:
            ident = f"MC-{i:02d}"
            filas.append(fila(ident, caso))
            bloque.append((ident, caso, valores, esperado(caso)))
            i += 1
        # Cada condicion debe tener un par de casos en el que solo ella cambia el resultado
        conjuncion = "&&" in nombre
        for k in range(len(condiciones)):
            def decision(v):
                return all(x == "V" for x in v) if conjuncion else "V" in v
            assert any(
                a[k] != "-" and b[k] != "-" and a[k] != b[k] and decision(a) != decision(b)
                and all(x == y or "-" in (x, y) for j, (x, y) in enumerate(zip(a, b)) if j != k)
                for _, a in casos for _, b in casos), (nombre, condiciones[k])
        bloques.append((nombre, condiciones, bloque))
    return filas, bloques


def main():
    carpeta = os.path.dirname(os.path.abspath(__file__))
    tablas = {"becas-combinatoria": combinatoria(), "becas-each-use": each_use(),
              "becas-pairwise": pairwise()[0], "becas-decisiones": decisiones(),
              "becas-mcdc": mcdc()[0]}
    for nombre, filas in tablas.items():
        with open(os.path.join(carpeta, nombre + ".csv"), "w", newline="", encoding="utf-8") as f:
            w = csv.writer(f, lineterminator="\n")
            w.writerow(["caso"] + NOMBRES + ["esperado"])
            w.writerows(filas)
        print(f"{nombre}: {len(filas)} casos")


if __name__ == "__main__":
    main()
