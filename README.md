# SKU maker

Script de terminal para generar los SKU y los barcodes de los productos de SHAR.

## Uso

```bash
python3 "SKU code.py"
```

El programa pregunta:

1. **entero** (todas las tallas de un modelo, para uno o varios colores) o **uno** (un solo SKU).
2. El modelo, el color (o el degradado si el modelo es `degradado`) y la talla o la edad.

Formato del SKU: `SHAR-<MODELO>-<COLOR><TALLA>`, por ejemplo `SHAR-INVIER-BL89`.

## Añadir modelos, colores o tallas

Añade una línea en el diccionario que toca al principio de `SKU code.py`
(`MODELOS`, `COLORES`, `DEGRADADOS`, `TALLAS_ADULTOS` o `TALLAS_NIÑOS`).

## Nota sobre los barcodes

Los barcodes son números aleatorios de 13 cifras que no se repiten dentro de una sesión.
No son códigos EAN-13 oficiales de GS1.
