#!/usr/bin/env python3
"""Parsimonia de Fitch con búsqueda exacta (branch and bound).

Uso: python scripts/parsimonia.py matriz.csv [--grupo-externo TAXON]

Los caracteres son no ordenados. '-' y '?' se tratan como dato faltante.
Informa la longitud mínima, el número de árboles binarios más parsimoniosos
(MPT), IC, IR y la frecuencia de cada grupo entre los MPT.
"""
import argparse
import csv
from collections import Counter


def leer(ruta):
    with open(ruta, encoding="utf-8") as f:
        filas = list(csv.reader(f))
    taxones = [f[0] for f in filas[1:]]
    columnas = list(zip(*[f[1:] for f in filas[1:]]))
    # Cada estado es un bit; los n caracteres se guardan como tupla de máscaras.
    mascaras = []
    minimos, maximos = 0, 0
    for col in columnas:
        estados = sorted({x for x in col if x not in "-?"})
        bit = {e: 1 << i for i, e in enumerate(estados)}
        todos = (1 << len(estados)) - 1
        mascaras.append([bit.get(x, todos) for x in col])
        cuenta = Counter(x for x in col if x not in "-?")
        minimos += len(estados) - 1
        maximos += sum(cuenta.values()) - max(cuenta.values())
    return taxones, list(zip(*mascaras)), minimos, maximos


def fitch(arbol, datos):
    """Longitud de un árbol binario dado como tuplas anidadas de índices."""
    if isinstance(arbol, int):
        return datos[arbol], 0
    a, la = fitch(arbol[0], datos)
    b, lb = fitch(arbol[1], datos)
    pasos, salida = la + lb, []
    for x, y in zip(a, b):
        if x & y:
            salida.append(x & y)
        else:
            salida.append(x | y)
            pasos += 1
    return tuple(salida), pasos


def insertar(arbol, hoja):
    yield (arbol, hoja)
    if not isinstance(arbol, int):
        for izq in insertar(arbol[0], hoja):
            yield (izq, arbol[1])
        for der in insertar(arbol[1], hoja):
            yield (arbol[0], der)


def buscar(datos, raiz):
    """La raíz queda fija en un taxón, así cada árbol no enraizado sale una vez."""
    orden = [i for i in range(len(datos)) if i != raiz]
    mejor, arboles = [10**9], []

    def extender(arbol, k):
        longitud = fitch((arbol, raiz), datos)[1]
        if longitud > mejor[0]:
            return
        if k == len(orden):
            if longitud < mejor[0]:
                mejor[0] = longitud
                arboles.clear()
            arboles.append(arbol)
            return
        for nuevo in insertar(arbol, orden[k]):
            extender(nuevo, k + 1)

    extender((orden[0], orden[1]), 2)
    return mejor[0], arboles


def grupos(arbol, salida):
    if isinstance(arbol, int):
        return frozenset([arbol])
    g = grupos(arbol[0], salida) | grupos(arbol[1], salida)
    salida.append(g)
    return g


def main():
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("matriz")
    p.add_argument("--grupo-externo", default="Asarum_caudatum")
    args = p.parse_args()
    taxones, datos, m, g = leer(args.matriz)
    raiz = taxones.index(args.grupo_externo)
    longitud, arboles = buscar(datos, raiz)
    print(f"Matriz: {args.matriz}")
    print(f"Longitud mínima (L): {longitud}")
    print(f"Árboles más parsimoniosos: {len(arboles)}")
    print(f"IC = {m / longitud:.2f}   IR = {(g - longitud) / (g - m):.2f}")
    cuenta = Counter()
    for a in arboles:
        s = []
        grupos(a, s)
        cuenta.update(x for x in s if len(x) < len(taxones) - 1)
    print(f"Grupos en al menos el 50 % de los árboles (raíz: {args.grupo_externo}):")
    for grupo, n in cuenta.most_common():
        if n / len(arboles) >= 0.5:
            print(f"  {100 * n / len(arboles):5.1f} %  " + ", ".join(taxones[i] for i in sorted(grupo)))


if __name__ == "__main__":
    main()
