import random

# Para añadir un modelo, color o degradado nuevo, solo añade una línea
# en el diccionario que toca. Todo lo demás funciona solo.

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
    "carbon-verde": "BK-GR",
    "blanco-azul": "WH-BL",
    "rosa-blanco": "PK-WH",
    "rosa-azul": "PK-BL",
}

# Tallas: talla -> código
TALLAS = {
    "36-37": "67",
    "38-39": "89",
    "40-41": "01",
    "42-43": "23",
    "44-45": "45",
}
TALLAS_ADULTOS = ["67", "89", "01", "23", "45"]
TALLAS_NIÑOS = ["14", "15", "16", "17", "18", "19", "20", "21", "22"]


def nuevo_barcode():
    return random.randint(1000000000000, 9999999999999)


def imprimir_tallas(sku, tallas, titulo):
    """Imprime un SKU por talla y después un barcode por talla."""
    for talla in tallas:
        print(f"{sku}{talla}")
    print(titulo + "\n")
    for _ in tallas:
        print(nuevo_barcode())


sku = "SHAR"
modelo = ""

while True:
    repe = input("Quieres hacer el producto entero, solo uno?? (introduce *entero*, *uno*) ")

    if repe == "uno":
        modelo = input("Que modelo es? ")
        sku += MODELOS.get(modelo, "")

        color = input("Que color es? ")
        if modelo == "degradado":
            cambioColor = input("¿De que color a que color se degrada? ")
            sku += DEGRADADOS.get(cambioColor, "")
        else:
            sku += COLORES.get(color, "")

        talla = input("Que talla es? ")
        sku += TALLAS.get(talla, "")
        print(sku)
        print(nuevo_barcode())

    if repe == "entero":
        modelo = input("¿Qué modelo estás buscando hacer los SKU's? ")
        if modelo in MODELOS:
            sku += MODELOS[modelo]
            edad = input("¿Este producto es para adultos o niños? (selciona *adultos*, *niños*) ")
            contadorColor = int(input("¿Cuantos colores tiene este producto? "))
            for i in range(contadorColor):
                sku = "SHAR" + MODELOS[modelo]
                if modelo == "degradado":
                    cambioColor = input("¿De que color a que color se degrada? ")
                    sku += DEGRADADOS.get(cambioColor, "")
                else:
                    nuevocolor = input("Color ")
                    sku += COLORES.get(nuevocolor, "")

                if edad == "adultos":
                    imprimir_tallas(sku, TALLAS_ADULTOS, "Barcodes: ")
                elif edad == "niños":
                    imprimir_tallas(sku, TALLAS_NIÑOS, "Barcodes:")
    elif modelo not in MODELOS:
        print("Este modelo no esta registrado. Porfavor regístralo correctamente" )
        guiaProducto = input("¿Quieres saber como se registra un producto nuevo? ")
        if guiaProducto == "si":
            print("Guía para resgistrar un producto nuevo:")
            print("- Haz copy paste de un producto en el if statement de un solo SKU y cambia todas las abreviaciones a las que quieras")
            print("- Haz copy paste de un producto en el if statement del SKU entero y cambia todas las abreviaciones a las que quieras")
        guiaColor = input("¿Quieres saber como se registra un color nuevo?")
        if guiaColor == "si":
            print("Guía para resgistrar un color nuevo:")
            print("- Haz copy paste de un color en el if statement de un solo SKU y cambia todas las abreviaciones a las que quieras")
            print("- Haz copy paste de un color en el if statement del SKU entero y cambia todas las abreviaciones a las que quieras")

    print("IMPORTANTE: Revisa porfavor que el barcode sea diferente a las demás")
    usar = input("¿Quieres volver a usar el SKU maker? ")
    if usar != "si":
        break
