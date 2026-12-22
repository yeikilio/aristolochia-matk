# Taller 3. De la descripción a la matriz

Elegimos ocho especies de *Aristolochia* y dos de grupo externo. Los caracteres salen de las descripciones originales.

| Especie | Grupo | Descripción |
|---|---|---|
| *A. hondurensis* | interno | Jiménez et al. (2023) |
| *A. longlinensis* | interno | Wu et al. (2015) |
| *A. hyperxantha* | interno | Zhu et al. (2017) |
| *A. zhuhaiensis* | interno | Wang et al. (2025) |
| *A. tongbiguanensis* | interno | Gong et al. (2018) |
| *A. pulvinata* | interno | Zhang et al. (2024) |
| *A. ferox* | interno | Wang et al. (2026) |
| *A. baiseensis* | interno | Nong et al. (2026) |
| *Saruma henryi* | externo | Oliver (1889) |
| *Asarum caudatum* | externo | Lindley (1831) |

## Caracteres

Evaluamos 14 candidatos según homología, independencia y claridad de los estados. Seis se descartaron, casi todos porque faltaban datos en las descripciones: verticilos y división del perianto, glándulas en las hojas, forma del limbo, indumento y polen. Quedaron ocho:

| Carácter | Estados observados |
|---|---|
| C1. Hábito | 0 trepador, 1 herbáceo |
| C2. Simetría de la flor | 0 y 1 (ver [correcciones](correcciones.md)) |
| C3. Manchas en el túbulo basal | 0 estrías, 1 manchas o puntos, 2 sin puntos visibles |
| C4. Forma general de la flor | 1 trompeta, 3 pulvinada, 4 limbo erecto |
| C5. Color del perianto | 0 morado oscuro, 1 blanquecino o amarillento |
| C6. Aspecto del túbulo basal | 0 liso, 4 líneas o puntos morados |
| C7. Forma de la hoja | 0 cordiforme, 2 lanceolada |
| C8. Columna | 0 presente, 1 ausente |

C3, C4 y C6 no aplican al grupo externo, que no tiene el túbulo floral de *Aristolochia*. Se codifican con `-`.

La matriz está en [`taller4_multiestado.csv`](../data/morfologia/taller4_multiestado.csv). Es la versión corregida que se usó en el taller 4.

## Clave dicotómica

1. Flor sin limbo erecto
   - Flor en trompeta: *A. longlinensis*
   - Flor pulvinada, túbulo con estrías: *A. pulvinata*
2. Flor con limbo erecto
   - Perianto blanquecino o amarillento
     - Túbulo liso, hoja cordiforme: *A. hyperxantha*
     - Túbulo con líneas o puntos morados, hoja lanceolada: *A. tongbiguanensis*
   - Perianto morado oscuro
     - Túbulo con líneas o puntos morados, hoja lanceolada: *A. ferox*
     - Túbulo liso, hoja lanceolada: *A. zhuhaiensis*
     - Túbulo liso, hoja cordiforme: *A. hondurensis* o *A. baiseensis*

Con estos caracteres *A. hondurensis* y *A. baiseensis* tienen codificación idéntica, así que la clave no las separa.

Una clave se ramifica, pero no es una filogenia: ordena rasgos útiles para identificar y no dice nada sobre ancestros comunes. El color es un buen ejemplo. Sirve para reconocer especies y varía demasiado para indicar parentesco.
