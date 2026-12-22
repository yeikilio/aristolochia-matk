# Taller 5. Marcador, BLAST y alineamiento

## Marcador

Partimos de los marcadores de Wanke et al. (2006): *rbcL*, *matK*, los intrones de *trnK* y *trnL*, y el espaciador *trnL-trnF*. Buscamos *rbcL* y *matK* en GenBank para cada especie desde Google Colab. Cinco de las diez no dieron resultados y se reemplazaron por especies más estudiadas.

Elegimos *matK* porque cambia más rápido que *rbcL* y ayuda más a separar especies cercanas.

## Secuencias

| Especie | Acceso | Longitud (pb) | Vacíos en el alineamiento |
|---|---|---|---|
| *A. ringens* | PP786657.1 | 1548 | 0.6 % |
| *A. grandiflora* | AB071812.1 | 1200 | 22.9 % |
| *A. hyperxantha* | PX868658.1 | 1533 | 1.5 % |
| *A. cordiflora* | KJ593772.1 | 682 | 56.2 % |
| *A. macrophylla* | PX868654.1 | 1533 | 1.5 % |
| *A. pulvinata* | PX868679.1 | 1536 | 1.4 % |
| *A. clematitis* | AB060767.1 | 1203 | 22.7 % |
| *A. baiseensis* | PX868681.1 | 1533 | 1.5 % |
| *Saruma henryi* | NC_039933.1 | 1527 | 1.9 % |
| *Asarum caudatum* | KX677131.1 | 807 | 48.2 % |

Las longitudes se midieron en los FASTA de este repositorio.

*A. cordiflora* y *Asarum caudatum* tienen cerca de la mitad del gen. Su posición se apoya en menos datos que la de las demás.

## BLAST

Los diez primeros resultados de cada búsqueda con `blastn` tuvieron un valor E de 0.0, lo que apoya que las secuencias son homólogas. Los de *A. clematitis* están en [`blastn_matK_A_clematitis_top10.fasta`](../data/secuencias/blastn_matK_A_clematitis_top10.fasta).

## Alineamiento

`mafft --auto` reproduce exactamente el alineamiento usado. Tiene 1557 sitios: 1276 constantes, 149 informativos para parsimonia y 132 con cambios en una sola secuencia.
