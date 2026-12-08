import random

# Para añadir un modelo, color, degradado o talla nuevo, solo añade una
# línea en el diccionario que toca. Todo lo demás funciona solo.

# Modelos: nombre -> código
MODELOS = {
    "invierno adulto": "-INVIER",
    "invierno max": "-INVMAX",
    "invierno niño": "-INVKID",
    "botas": "-BOTKID",
    "fantasma": "-HALWEN",
    "noel": "-CHRMAS",
    "niño agarre": "-CLAGAK",
    "helado": "-HELADO",
    "degradado": "-DEGR",
    "salpicadas": "-DOTS",
    "abstractas": "-ABSTRA",
    "originales": "-CLASAD",
    "pirata": "-PIRATA",
    "retro": "-SALPICA",
}

# Colores: nombre -> código
COLORES = {
    "azul": "-BL",
    "gris": "-GR",
    "carbon": "-BK",
    "beige": "-PA",
    "rosa": "-PK",
    "verde": "-GN",
    "naranja": "-OR",
    "rojo": "-RD",
    "blanco": "-WH",
    "morado": "-PU",
    "amarillo": "-YE",
}

# Degradados (solo para el modelo "degradado"): colores -> código
DEGRADADOS = {
    "carbon-verde": "-BK-GR",
    "blanco-azul": "-WH-BL",
    "rosa-blanco": "-PK-WH",
    "rosa-azul": "-PK-BL",
}

# Tallas: talla -> código
TALLAS_ADULTOS = {
    "36-37": "67",
    "38-39": "89",
    "40-41": "01",
    "42-43": "23",
    "44-45": "45",
}
TALLAS_NIÑOS = {t: t for t in ["14", "15", "16", "17", "18", "19", "20", "21", "22"]}
TALLAS = {**TALLAS_ADULTOS, **TALLAS_NIÑOS}

# Barcodes ya generados en esta sesión, para no repetir ninguno
barcodes_usados = set()


def nuevo_barcode():
    """Devuelve un barcode de 13 cifras que no se ha usado en esta sesión."""
    while True:
        barcode = random.randint(1000000000000, 9999999999999)
        if barcode not in barcodes_usados:
            barcodes_usados.add(barcode)
            return barcode


def preguntar(pregunta, opciones):
    """Pregunta hasta que la respuesta sea una de las opciones válidas."""
    while True:
        respuesta = input(pregunta).strip().lower()
        if respuesta in opciones:
            return respuesta
        print(f"'{respuesta}' no es válido. Opciones: {', '.join(opciones)}")


def preguntar_numero(pregunta):
    """Pregunta hasta que la respuesta sea un número entero positivo."""
    while True:
        respuesta = input(pregunta).strip()
        if respuesta.isdigit() and int(respuesta) > 0:
            return int(respuesta)
        print("Escribe un número mayor que 0.")


def preguntar_color(modelo):
    """Devuelve el código de color (o de degradado si el modelo es degradado)."""
    if modelo == "degradado":
        return DEGRADADOS[preguntar("¿De qué color a qué color se degrada? ", DEGRADADOS)]
    return COLORES[preguntar("¿Qué color es? ", COLORES)]


def imprimir_tallas(sku, tallas):
    """Imprime un SKU por talla y después un barcode por talla."""
    for codigo in tallas.values():
        print(f"{sku}{codigo}")
    print("Barcodes:\n")
    for _ in tallas:
        print(nuevo_barcode())


while True:
    repe = preguntar("¿Quieres hacer el producto entero o solo uno? (introduce *entero*, *uno*) ",
                     ["entero", "uno"])
    modelo = preguntar("¿Qué modelo es? ", MODELOS)
    base = "SHAR" + MODELOS[modelo]

    if repe == "uno":
        sku = base + preguntar_color(modelo)
        talla = preguntar("¿Qué talla es? ", TALLAS)
        print(sku + TALLAS[talla])
        print(nuevo_barcode())
    else:
        edad = preguntar("¿Este producto es para adultos o niños? (selecciona *adultos*, *niños*) ",
                         ["adultos", "niños"])
        tallas = TALLAS_ADULTOS if edad == "adultos" else TALLAS_NIÑOS
        contadorColor = preguntar_numero("¿Cuántos colores tiene este producto? ")
        for i in range(contadorColor):
            sku = base + preguntar_color(modelo)
            imprimir_tallas(sku, tallas)

    print("Si falta un modelo, color o talla, añádelo en su diccionario al principio del código.")
    print("IMPORTANTE: los barcodes no se repiten en esta sesión, pero revisa que no estén ya usados en productos anteriores.")
    usar = input("¿Quieres volver a usar el SKU maker? ").strip().lower()
    if usar != "si" and usar != "sí":
        break
