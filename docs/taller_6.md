# Taller 6. Modelo y máxima verosimilitud

## Matriz morfológica con las nuevas especies

Para comparar con *matK* rehicimos la matriz con las cinco especies de reemplazo ([`taller6_binaria.csv`](../data/morfologia/taller6_binaria.csv)). Tiene muchos datos faltantes.

![Árboles de parsimonia del taller 6](../figuras/parsimonia_taller6.png)

Figura generada con inteligencia artificial para el taller. Hay 525 árboles de 13 pasos (IC 0.92, IR 0.86).

## Modelo

```bash
iqtree2 -s matK_alineado.fasta -m MFP -B 1000 -nt AUTO
iqtree2 -s matK_alineado.fasta -m MFP --merit AIC -B 1000 -nt AUTO --prefix matK_AIC
```

BIC y AIC eligieron el mismo modelo, **K3Pu+F+G4**: tres tasas de sustitución, frecuencias de bases tomadas del alineamiento y variación de tasas entre sitios (gamma con α = 0.48).

| Criterio | Puntaje | lnL |
|---|---|---|
| BIC | 7896.88 | −3863.91 |
| AIC | 7773.81 | −3863.91 |

Las dos corridas dan la misma topología. La figura del [README](../README.md) usa la de BIC.

## Morfología y *matK*

| Pregunta | Parsimonia (morfología) | ML (*matK*) |
|---|---|---|
| ¿*Aristolochia* es un grupo aparte del externo? | No: *A. clematitis* se une a *Saruma* | Sí, soporte 100 |
| Especie más cercana a *A. ringens* | Sin resolver en el consenso | *A. cordiflora* (97) |
| ¿*A. hyperxantha* + *A. baiseensis*? | En el 60 % de los árboles | No: *A. hyperxantha* se une a *A. pulvinata*, con soporte bajo (55) |
| ¿Se separa el grupo de *Siphisia*? | No | Sí, soporte 100 |

*A. clematitis* se une a *Saruma* en la morfología porque comparten el perianto claro y son herbáceas, igual que *Asarum*. Son solo dos caracteres: los demás no aplican en *Saruma*.

## Límites

- *matK* es un solo gen del cloroplasto. Su historia puede diferir de la de las especies.
- *A. cordiflora* y *Asarum caudatum* tienen secuencias parciales.
- El siguiente paso sería sumar *rbcL*, *trnL-trnF* y un marcador nuclear como ITS.
