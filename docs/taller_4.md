# Taller 4. Parsimonia

La matriz multiestado se pasó a caracteres binarios, uno por cada estado de C3 y C4. C2 y C8 separan los mismos grupos que C1, así que se omitieron al dibujar el árbol a mano.

## Árbol a mano

```
((((ferox, tongbiguanensis), zhuhaiensis), (pulvinata, longlinensis), hyperxantha, baiseensis, hondurensis), (Asarum, Saruma))
```

| Medida | Valor |
|---|---|
| Longitud (L) | 16 |
| Mínimo posible | 12 |
| Máximo posible | 24 |
| Índice de consistencia (IC) | 0.75 |
| Índice de retención (IR) | 0.67 |
| IC reescalado | 0.50 |

Estos valores corresponden a la matriz binaria completa, con 12 columnas. La búsqueda exacta confirma que 16 es la longitud mínima: el árbol a mano es óptimo, aunque no es el único.

## Búsqueda exacta

![Árboles de parsimonia del taller 4](../figuras/parsimonia_taller4.png)

Figura generada con inteligencia artificial para el taller, con la matriz multiestado.

| Matriz | L | IC | IR | Árboles igual de cortos |
|---|---|---|---|---|
| Multiestado (8 caracteres) | 13 | 0.77 | 0.70 | 894 |
| Binaria (12 columnas) | 16 | 0.75 | 0.67 | 402 |

Los árboles se cuentan totalmente resueltos. Muchos solo difieren en ramas que ningún carácter apoya.

El consenso estricto conserva un solo grupo dentro del árbol: *Aristolochia* frente al grupo externo. *A. ferox* + *A. tongbiguanensis* aparece en el 76.5 % de los árboles de la matriz multiestado. El conflicto principal es entre C6 (túbulo con líneas moradas) y C7 (hoja lanceolada), porque no pueden ser ambos cambios únicos en el mismo árbol.

## Límites

La parsimonia prefiere el árbol con menos cambios, pero la evolución no tiene por qué seguir el camino más corto. Las convergencias y las reversiones engañan al conteo. Aquí además hay pocos caracteres para diez especies, y por eso tantos árboles empatan.
