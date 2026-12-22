#!/usr/bin/env python3
"""Dibuja el árbol ML de matK enraizado con Saruma + Asarum.

Uso: python scripts/figura_arbol.py [arbol.treefile] [salida.png]
"""
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from Bio import Phylo

NOMBRES = {
    "PP786657.1": "Aristolochia ringens", "AB071812.1": "Aristolochia grandiflora",
    "PX868658.1": "Aristolochia hyperxantha", "KJ593772.1": "Aristolochia cordiflora",
    "PX868654.1": "Aristolochia macrophylla", "PX868679.1": "Aristolochia pulvinata",
    "AB060767.1": "Aristolochia clematitis", "PX868681.1": "Aristolochia baiseensis",
    "NC_039933.1": "Saruma henryi", "KX677131.1": "Asarum caudatum",
}
EXTERNO = {"Saruma henryi", "Asarum caudatum"}

entrada = sys.argv[1] if len(sys.argv) > 1 else "results/ml_bic/matK_BIC.treefile"
salida = sys.argv[2] if len(sys.argv) > 2 else "figuras/arbol_ml_matK.png"
arbol = Phylo.read(entrada, "newick")
for t in arbol.get_terminals():
    t.name = NOMBRES[t.name.split("_c")[0]]
todos = frozenset(t.name for t in arbol.get_terminals())


def division(clado):
    g = frozenset(t.name for t in clado.get_terminals())
    return frozenset([g, todos - g])


# El soporte pertenece a la división de taxones, no al nodo: se guarda antes de enraizar.
soporte = {division(c): c.confidence for c in arbol.get_nonterminals() if c.confidence is not None}
externo = [t for t in arbol.get_terminals() if t.name in EXTERNO]
largo = arbol.common_ancestor(externo).branch_length
arbol.root_with_outgroup(externo, outgroup_branch_length=largo / 2)
arbol.ladderize()

hojas = arbol.get_terminals()
y = {t: -i for i, t in enumerate(hojas)}
for c in arbol.get_nonterminals(order="postorder"):
    y[c] = (y[c.clades[0]] + y[c.clades[-1]]) / 2
x = arbol.depths()

fig, ax = plt.subplots(figsize=(9, 5))
for c in arbol.get_nonterminals():
    ax.plot([x[c]] * 2, [y[c.clades[0]], y[c.clades[-1]]], color="black", lw=1.4)
    for h in c.clades:
        ax.plot([x[c], x[h]], [y[h]] * 2, color="black", lw=1.4)
    s = soporte.get(division(c))
    if c is not arbol.root and s is not None:
        # Sobre la rama si es larga; a la derecha del nodo si no cabe.
        if c.branch_length > 0.008:
            ax.text(x[c] - 0.0008, y[c] + 0.06, f"{s:.0f}", ha="right", va="bottom", fontsize=8)
        else:
            ax.text(x[c] + 0.0008, y[c], f"{s:.0f}", ha="left", va="center", fontsize=8)
for t in hojas:
    ax.text(x[t] + 0.0015, y[t], t.name, va="center", style="italic", fontsize=10,
            color="dimgray" if t.name in EXTERNO else "black")
base = -len(hojas) + 0.2
ax.plot([0, 0.01], [base] * 2, color="black", lw=1.4)
ax.text(0.005, base - 0.15, "0.01 sustituciones/sitio", ha="center", va="top", fontsize=8)
ax.set_xlim(-0.002, max(x.values()) + 0.035)
ax.set_ylim(base - 0.8, 0.6)
ax.axis("off")
fig.savefig(salida, dpi=200, bbox_inches="tight")
print("Figura guardada en", salida)
