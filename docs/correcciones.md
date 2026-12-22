# Correcciones a los talleres

Diferencias entre los talleres entregados y lo que encontramos al repetir los análisis. Los resúmenes de este repositorio ya usan la versión corregida, salvo donde se indica.

## Afectan los resultados o su interpretación

**La búsqueda de *A. zhuhaiensis* tenía un error de escritura (taller 5).** El código buscó «zhuhaien**ses**» y devolvió cero secuencias, así que la especie se reemplazó por *A. cordiflora*. GenBank sí tiene su plastoma completo, con *matK* (PX868671.1). Incluso aparece en nuestro BLAST de *A. baiseensis*. El reemplazo no era necesario. El árbol actual no la incluye.

**El primer intento con IQ-TREE no falló por un filtro de longitud (taller 6).** Falló porque el archivo `multifasta_matK_completo.fasta` no estaba alineado, e IQ-TREE exige que todas las secuencias midan lo mismo. El segundo comando funcionó porque usaba `matK_alineado.fasta`, no por las opciones añadidas.

**El grupo externo no coincide en los dos árboles (taller 6).** En el consenso estricto de la morfología, *Saruma* queda junto a *A. clematitis*. Solo el árbol de *matK* separa por completo a *Aristolochia*.

**No son cuatro árboles igual de parsimoniosos (taller 4).** La figura muestra dos de los 894 árboles más cortos y dos consensos.

**Hay dos longitudes distintas en el taller 4.** La tabla da L = 16 y la figura L = 13. Ambas son correctas: la primera usa la matriz binaria y la segunda la multiestado.

## Codificación y datos

**Los nombres de los estados de C2 están invertidos (talleres 3 y 4).** La matriz llama actinomorfas a las flores de *Aristolochia* y zigomorfas a las de *Saruma* y *Asarum*. Es al revés. Como solo cambian las etiquetas, los árboles no se alteran. El Excel original conserva el error.

**La Tabla 3 tenía dos versiones que no coincidían (taller 3).** Se corrigieron cuatro celdas antes del taller 4: C5 de *A. hondurensis*, C3 de *A. hyperxantha*, y C3 y C6 de *A. baiseensis*. El detalle está en la hoja «Notas» de [`taller4_matriz.xlsx`](../data/morfologia/taller4_matriz.xlsx).

**Las longitudes de varias secuencias no coinciden con los FASTA (talleres 5 y 6).** Por ejemplo, *A. hyperxantha* figura con 1501 pb y su archivo tiene 1533. La tabla corregida está en [taller_5.md](taller_5.md).

## Nomenclatura (taller 1)

- El texto da dos lectotipos, *A. arborescens* y *A. rotunda*. Falta confirmar cuál es el correcto, y por eso el resumen no lo menciona.
- El texto fecha la obra de Tournefort en 1671 y la línea de tiempo en 1700. La fecha de *Institutiones Rei Herbariae* es 1700.
- «Schtdl» aparece en la lista de sinónimos, pero es la abreviatura de un autor, no un género.
- *Locheia* (λοχεία) significa «parto», no «vientre».

## Referencias (taller 1)

Seis referencias tenían datos que no corresponden a su DOI:

| Cita en el taller | Problema | Qué hacer |
|---|---|---|
| Bai et al. (2023) | El DOI no existe; título y coautores no coinciden | Usar 10.3389/fpls.2023.1119041 |
| Buchwalder et al. (2014) | El artículo trata del subgénero *Pararistolochia*, no de *Siphisia* | Corregir el título |
| Ohi-Toma et al. (2006) | El DOI es de Wanke et al. (2006) y el título no coincide | Usar 10.1600/036364406778388656 |
| Wanke et al. (2013) | El DOI es de otro artículo, de González et al. | Reemplazar o quitar |
| González y Rudall (2003) | El DOI no existe y no encontramos ese título | Quizá sea su artículo sobre óvulo y semilla, citado en el taller 3 |
| Borsch et al. (2003) | El DOI es de González y Rudall (2003) | No encontramos el artículo citado |
