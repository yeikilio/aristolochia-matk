# Filogenia de *Aristolochia*: morfología y *matK*

Proyecto del curso Sistemática General (Pontificia Universidad Javeriana, 2026).

Autores: Jacobo Romero Ospina y Carlos Daniel Sandoval S.
Profesor: Lucas Barrientos

Seguimos un mismo género, *Aristolochia* L., a lo largo de cinco talleres. Primero revisamos su historia nomenclatural. Después codificamos caracteres morfológicos y buscamos árboles por parsimonia. Al final alineamos secuencias del gen plastidial *matK* e inferimos un árbol por máxima verosimilitud (ML).

## Resultado

![Árbol de máxima verosimilitud de matK](figuras/arbol_ml_matK.png)

Árbol ML de *matK* para 10 especies, con modelo K3Pu+F+G4. Los números son soportes de bootstrap ultrarrápido (1000 réplicas). La raíz está entre *Aristolochia* y el grupo externo, *Saruma henryi* + *Asarum caudatum*.

- Las ocho especies de *Aristolochia* forman dos grupos, ambos con soporte de 100. Uno reúne a *A. macrophylla*, *A. baiseensis*, *A. hyperxantha* y *A. pulvinata*. El otro, a *A. clematitis*, *A. grandiflora*, *A. ringens* y *A. cordiflora*.
- El primer grupo corresponde al subgénero *Siphisia*, que Zhu et al. (2019) tratan como el género *Isotrema*. Nuestro árbol es compatible con esa separación, pero un solo gen no decide el rango.
- *A. ringens* y *A. cordiflora* son especies hermanas (97).
- Dos nodos quedan sin resolver: *A. hyperxantha* + *A. pulvinata* (55) y la posición de *A. grandiflora* (60).
- La morfología resuelve mucho menos. Con la matriz del taller 6 hay 525 árboles igual de cortos, y todos agrupan a *A. clematitis* con *Saruma*.

Este es el árbol de un gen, no necesariamente el de las especies.

## Recorrido

| Taller | Tema | Resumen |
|---|---|---|
| 1 | Nomenclatura e historia del género | [docs/taller_1.md](docs/taller_1.md) |
| 3 | De la descripción a la matriz de caracteres | [docs/taller_3.md](docs/taller_3.md) |
| 4 | Parsimonia | [docs/taller_4.md](docs/taller_4.md) |
| 5 | Elección del marcador, BLAST y alineamiento | [docs/taller_5.md](docs/taller_5.md) |
| 6 | Selección de modelo y máxima verosimilitud | [docs/taller_6.md](docs/taller_6.md) |

Al organizar el repositorio repetimos los análisis y encontramos errores en los talleres entregados. Están en [docs/correcciones.md](docs/correcciones.md). Las fuentes, con sus DOI revisados, están en [docs/referencias.md](docs/referencias.md).

## Cambio de especies

Los talleres 3 y 4 no usan las mismas especies que el 5 y el 6. Cinco se reemplazaron porque la búsqueda en GenBank no devolvió secuencias:

| Talleres 3 y 4 | Talleres 5 y 6 |
|---|---|
| *A. hondurensis* | *A. ringens* |
| *A. longlinensis* | *A. grandiflora* |
| *A. zhuhaiensis* | *A. cordiflora* |
| *A. tongbiguanensis* | *A. macrophylla* |
| *A. ferox* | *A. clematitis* |

*A. hyperxantha*, *A. pulvinata*, *A. baiseensis* y el grupo externo se mantuvieron. Por eso el árbol ML solo se puede comparar con la matriz del taller 6, no con la del taller 4.

## Estructura

```
data/secuencias/     matK por especie, multifasta y resultados de BLAST
data/alineamiento/   alineamiento de MAFFT (10 secuencias, 1557 sitios)
data/morfologia/     matrices de caracteres de los talleres 4 y 6
results/ml_bic/      IQ-TREE con selección de modelo por BIC
results/ml_aic/      IQ-TREE con selección de modelo por AIC
results/parsimonia/  salida de scripts/parsimonia.py
scripts/             análisis y figura
figuras/             figuras de los talleres y árbol final
docs/                resumen de cada taller, correcciones y referencias
```

En los archivos de IQ-TREE las secuencias aparecen con su número de acceso. La tabla de equivalencias está en [docs/taller_5.md](docs/taller_5.md).

## Repetir el análisis

```bash
conda env create -f environment.yml
conda activate aristolochia-matk
bash scripts/analisis.sh
python scripts/figura_arbol.py
```

`analisis.sh` tarda unos segundos y escribe en `results/reproduccion/`, sin tocar los resultados originales. El alineamiento sale idéntico. En IQ-TREE se repiten el modelo y la topología, aunque los soportes pueden variar unos pocos puntos.

## Uso de inteligencia artificial

En los talleres se usaron Claude, Gemini y LeapSpace para buscar literatura, corregir ortografía, dar formato a citas y generar figuras, entre ellas la línea de tiempo y los árboles de parsimonia. Claude Code organizó este repositorio, redactó los resúmenes a partir de los talleres, escribió los scripts y repitió los análisis para verificar la certeza de estos.
