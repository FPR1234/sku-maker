import random

# Modelos:

# inviernoAdulto = INVIER
# inviernoMax = INVMAX
# inviernoNiño = INVKID
# botas = BOTKID
# fantasma = HALWEN
# noel = CHRMAS
# niñoAgarre = CLAGAK
# helado = HELADO
# degradado = DEGR
# salpicadas = DOTS
# abstractas = ABSTRA
# retro = SALPICA
# originales = CLASAD
# pirata = PIRATA

# Colores:

# azul = BL
# gris = GR
# carbon = BK
# beige = PA
# rosa = PK
# verde = GN
# naranja = OR
# rojo = RD
# blanco = WH
# morado = PU
# amarillo = YE

# Tallas
# 14
# 15
# 16
# 17
# 18
# 19
# 20
# 21
# 22
# 36-37 = 67
# 38-39 = 89
# 40-41 = 01
# 42-43 = 23
# 44-45 = 45

sku = "SHAR"
x = True
modelo = ""

def join(s):
    str1 = ""
    for ele in s:
        str1 += ele
    return str1

while x == True:
    repe = input("Quieres hacer el producto entero, solo uno?? (introduce *entero*, *uno*) ")
    if repe == "uno":
        sku = list(sku)
        modelo = input("Que modelo es? ")
        if modelo == "invierno adulto":
            sku.append("-INVIER")
        elif modelo == "invierno max":
            sku.append("-INVMAX")
        elif modelo == "invierno niño":
            sku.append("-INVKID")
        elif modelo == "botas":
            sku.append("-BOTKID")
        elif modelo == "fantasma":
            sku.append("-HALWEN")
        elif modelo == "noel":
            sku.append("-CHRMAS")
        elif modelo == "niño agarre":
            sku.append("-CLAGAK")
        elif modelo == "helado":
            sku.append("-HELADO")
        elif modelo == "degradado":
            sku.append("-DEGR")
        elif modelo == "salpicadas":
            sku.append("-DOTS")
        elif modelo == "abstractas":
            sku.append("-ABSTRA")
        elif modelo == "originales":
            sku.append("-CLASAD")
        elif modelo == "pirata":
            sku.append("-PIRATA")
        elif modelo == "retro":
            sku.append("-SALPICA")

        color = input("Que color es? ")
        if modelo == "degradado":
            cambioColor = input("¿De que color a que color se degrada? ")
            if cambioColor == "carbon-verde":
                sku.append("BK-GR")
            elif cambioColor == "blanco-azul":
                sku.append("WH-BL")
            elif cambioColor == "rosa-blanco":
                sku.append("PK-WH")
            elif cambioColor == "rosa-azul":
                sku.append("PK-BL")
        elif color == "azul":
            sku.append("-BL")
        elif color == "gris":
            sku.append("-GR")
        elif color == "carbon":
            sku.append("-BK")
        elif color == "beige":
            sku.append("-PA")
        elif color == "rosa":
            sku.append("-PK")
        elif color == "verde":
            sku.append("-GN")
        elif color == "naranja":
            sku.append("-OR")
        elif color == "rojo":
            sku.append("-RD")
        elif color == "blanco":
            sku.append("-WH")
        elif color == "morado":
            sku.append("-PU")
        elif color == "amarillo":
            sku.append("-YE")

        talla = (input("Que talla es? "))
        if talla == "36-37":
            sku.append("67")
        elif talla == "38-39":
            sku.append("89")
        elif talla == "40-41":
            sku.append("01")
        elif talla == "42-43":
            sku.append("23")
        elif talla == "44-45":
            sku.append("45")
        sku = join(sku)
        print(sku)
        barcode = random.randint(1000000000000, 9999999999999)
        print(barcode)

    if repe == "entero":
        sku = list(sku)
        modelo = input("¿Qué modelo estás buscando hacer los SKU's? ")
        if modelo == "invierno adulto":
            sku.append("-INVIER")
            edad = input("¿Este producto es para adultos o niños? (selciona *adultos*, *niños*) ")
            contadorColor = int(input("¿Cuantos colores tiene este producto? "))
            for i in range(contadorColor):
                sku = "SHAR-INVIER"
                sku = list(sku)
                nuevocolor = input("Color ")
                if nuevocolor == "azul":
                    sku.append("-BL")
                elif nuevocolor == "gris":
                    sku.append("-GR")
                elif nuevocolor == "carbon":
                    sku.append("-BK")
                elif nuevocolor == "beige":
                    sku.append("-PA")
                elif nuevocolor == "rosa":
                    sku.append("-PK")
                elif nuevocolor == "verde":
                    sku.append("-GN")
                elif nuevocolor == "naranja":
                    sku.append("-OR")
                elif nuevocolor == "rojo":
                    sku.append("-RD")
                elif nuevocolor == "blanco":
                    sku.append("-WH")
                elif nuevocolor == "morado":
                    sku.append("-PU")
                elif nuevocolor == "amarillo":
                    sku.append("-YE")
                if edad == "adultos":
                    sku = join(sku)
                    print(f"{sku}67")
                    print(f"{sku}89")
                    print(f"{sku}01")
                    print(f"{sku}23")
                    print(f"{sku}45")
                    print("Barcodes: " + "\n")
                    print(random.randint(1000000000000, 9999999999999))
                    print(random.randint(1000000000000, 9999999999999))
                    print(random.randint(1000000000000, 9999999999999))
                    print(random.randint(1000000000000, 9999999999999))
                    print(random.randint(1000000000000, 9999999999999))
                elif edad == "niños":
                    sku = join(sku)
                    print(f"{sku}14")
                    print(f"{sku}15")
                    print(f"{sku}16")
                    print(f"{sku}17")
                    print(f"{sku}18")
                    print(f"{sku}19")
                    print(f"{sku}20")
                    print(f"{sku}21")
                    print(f"{sku}22")
                    print("Barcodes:" + "\n")
                    print(random.randint(1000000000000, 9999999999999))
                    print(random.randint(1000000000000, 9999999999999))
                    print(random.randint(1000000000000, 9999999999999))
                    print(random.randint(1000000000000, 9999999999999))
                    print(random.randint(1000000000000, 9999999999999))
                    print(random.randint(1000000000000, 9999999999999))
                    print(random.randint(1000000000000, 9999999999999))
                    print(random.randint(1000000000000, 9999999999999))
                    print(random.randint(1000000000000, 9999999999999))
        elif modelo == "invierno max":
            sku.append("-INVMAX")
            edad = input("¿Este producto es para adultos o niños? (selciona *adultos*, *niños*) ")
            contadorColor = int(input("¿Cuantos colores tiene este producto? "))
            for i in range(contadorColor):
                sku = "SHAR-INVMAX"
                sku = list(sku)
                nuevocolor = input("Color ")
                if nuevocolor == "azul":
                    sku.append("-BL")
                elif nuevocolor == "gris":
                    sku.append("-GR")
                elif nuevocolor == "carbon":
                    sku.append("-BK")
                elif nuevocolor == "beige":
                    sku.append("-PA")
                elif nuevocolor == "rosa":
                    sku.append("-PK")
                elif nuevocolor == "verde":
                    sku.append("-GN")
                elif nuevocolor == "naranja":
                    sku.append("-OR")
                elif nuevocolor == "rojo":
                    sku.append("-RD")
                elif nuevocolor == "blanco":
                    sku.append("-WH")
                elif nuevocolor == "morado":
                    sku.append("-PU")
                elif nuevocolor == "amarillo":
                    sku.append("-YE")
                if edad == "adultos":
                    sku = join(sku)
                    print(f"{sku}67")
                    print(f"{sku}89")
                    print(f"{sku}01")
                    print(f"{sku}23")
                    print(f"{sku}45")
                    print("Barcodes: " + "\n")
                    print(random.randint(1000000000000, 9999999999999))
                    print(random.randint(1000000000000, 9999999999999))
                    print(random.randint(1000000000000, 9999999999999))
                    print(random.randint(1000000000000, 9999999999999))
                    print(random.randint(1000000000000, 9999999999999))
                elif edad == "niños":
                    sku = join(sku)
                    print(f"{sku}14")
                    print(f"{sku}15")
                    print(f"{sku}16")
                    print(f"{sku}17")
                    print(f"{sku}18")
                    print(f"{sku}19")
                    print(f"{sku}20")
                    print(f"{sku}21")
                    print(f"{sku}22")
                    print("Barcodes:" + "\n")
                    print(random.randint(1000000000000, 9999999999999))
                    print(random.randint(1000000000000, 9999999999999))
                    print(random.randint(1000000000000, 9999999999999))
                    print(random.randint(1000000000000, 9999999999999))
                    print(random.randint(1000000000000, 9999999999999))
                    print(random.randint(1000000000000, 9999999999999))
                    print(random.randint(1000000000000, 9999999999999))
                    print(random.randint(1000000000000, 9999999999999))
                    print(random.randint(1000000000000, 9999999999999))
        elif modelo == "invierno niño":
            sku.append("-INVKID")
            edad = input("¿Este producto es para adultos o niños? (selciona *adultos*, *niños*) ")
            contadorColor = int(input("¿Cuantos colores tiene este producto? "))
            for i in range(contadorColor):
                sku = "SHAR-INVKID"
                sku = list(sku)
                nuevocolor = input("Color ")
                if nuevocolor == "azul":
                    sku.append("-BL")
                elif nuevocolor == "gris":
                    sku.append("-GR")
                elif nuevocolor == "carbon":
                    sku.append("-BK")
                elif nuevocolor == "beige":
                    sku.append("-PA")
                elif nuevocolor == "rosa":
                    sku.append("-PK")
                elif nuevocolor == "verde":
                    sku.append("-GN")
                elif nuevocolor == "naranja":
                    sku.append("-OR")
                elif nuevocolor == "rojo":
                    sku.append("-RD")
                elif nuevocolor == "blanco":
                    sku.append("-WH")
                elif nuevocolor == "morado":
                    sku.append("-PU")
                elif nuevocolor == "amarillo":
                    sku.append("-YE")
                if edad == "adultos":
                    sku = join(sku)
                    print(f"{sku}67")
                    print(f"{sku}89")
                    print(f"{sku}01")
                    print(f"{sku}23")
                    print(f"{sku}45")
                    print("Barcodes: " + "\n")
                    print(random.randint(1000000000000, 9999999999999))
                    print(random.randint(1000000000000, 9999999999999))
                    print(random.randint(1000000000000, 9999999999999))
                    print(random.randint(1000000000000, 9999999999999))
                    print(random.randint(1000000000000, 9999999999999))
                elif edad == "niños":
                    sku = join(sku)
                    print(f"{sku}14")
                    print(f"{sku}15")
                    print(f"{sku}16")
                    print(f"{sku}17")
                    print(f"{sku}18")
                    print(f"{sku}19")
                    print(f"{sku}20")
                    print(f"{sku}21")
                    print(f"{sku}22")
                    print("Barcodes:" + "\n")
                    print(random.randint(1000000000000, 9999999999999))
                    print(random.randint(1000000000000, 9999999999999))
                    print(random.randint(1000000000000, 9999999999999))
                    print(random.randint(1000000000000, 9999999999999))
                    print(random.randint(1000000000000, 9999999999999))
                    print(random.randint(1000000000000, 9999999999999))
                    print(random.randint(1000000000000, 9999999999999))
                    print(random.randint(1000000000000, 9999999999999))
                    print(random.randint(1000000000000, 9999999999999))
        elif modelo == "botas":
            sku.append("-BOTKID")
            edad = input("¿Este producto es para adultos o niños? (selciona *adultos*, *niños*) ")
            contadorColor = int(input("¿Cuantos colores tiene este producto? "))
            for i in range(contadorColor):
                sku = "SHAR-BOTKID"
                sku = list(sku)
                nuevocolor = input("Color ")
                if nuevocolor == "azul":
                    sku.append("-BL")
                elif nuevocolor == "gris":
                    sku.append("-GR")
                elif nuevocolor == "carbon":
                    sku.append("-BK")
                elif nuevocolor == "beige":
                    sku.append("-PA")
                elif nuevocolor == "rosa":
                    sku.append("-PK")
                elif nuevocolor == "verde":
                    sku.append("-GN")
                elif nuevocolor == "naranja":
                    sku.append("-OR")
                elif nuevocolor == "rojo":
                    sku.append("-RD")
                elif nuevocolor == "blanco":
                    sku.append("-WH")
                elif nuevocolor == "morado":
                    sku.append("-PU")
                elif nuevocolor == "amarillo":
                    sku.append("-YE")
                if edad == "adultos":
                    sku = join(sku)
                    print(f"{sku}67")
                    print(f"{sku}89")
                    print(f"{sku}01")
                    print(f"{sku}23")
                    print(f"{sku}45")
                    print("Barcodes: " + "\n")
                    print(random.randint(1000000000000, 9999999999999))
                    print(random.randint(1000000000000, 9999999999999))
                    print(random.randint(1000000000000, 9999999999999))
                    print(random.randint(1000000000000, 9999999999999))
                    print(random.randint(1000000000000, 9999999999999))
                elif edad == "niños":
                    sku = join(sku)
                    print(f"{sku}14")
                    print(f"{sku}15")
                    print(f"{sku}16")
                    print(f"{sku}17")
                    print(f"{sku}18")
                    print(f"{sku}19")
                    print(f"{sku}20")
                    print(f"{sku}21")
                    print(f"{sku}22")
                    print("Barcodes:" + "\n")
                    print(random.randint(1000000000000, 9999999999999))
                    print(random.randint(1000000000000, 9999999999999))
                    print(random.randint(1000000000000, 9999999999999))
                    print(random.randint(1000000000000, 9999999999999))
                    print(random.randint(1000000000000, 9999999999999))
                    print(random.randint(1000000000000, 9999999999999))
                    print(random.randint(1000000000000, 9999999999999))
                    print(random.randint(1000000000000, 9999999999999))
                    print(random.randint(1000000000000, 9999999999999))
        elif modelo == "fantasma":
            sku.append("-HALWEN")
            edad = input("¿Este producto es para adultos o niños? (selciona *adultos*, *niños*) ")
            contadorColor = int(input("¿Cuantos colores tiene este producto? "))
            for i in range(contadorColor):
                sku = "SHAR-HALWEN"
                sku = list(sku)
                nuevocolor = input("Color ")
                if nuevocolor == "azul":
                    sku.append("-BL")
                elif nuevocolor == "gris":
                    sku.append("-GR")
                elif nuevocolor == "carbon":
                    sku.append("-BK")
                elif nuevocolor == "beige":
                    sku.append("-PA")
                elif nuevocolor == "rosa":
                    sku.append("-PK")
                elif nuevocolor == "verde":
                    sku.append("-GN")
                elif nuevocolor == "naranja":
                    sku.append("-OR")
                elif nuevocolor == "rojo":
                    sku.append("-RD")
                elif nuevocolor == "blanco":
                    sku.append("-WH")
                elif nuevocolor == "morado":
                    sku.append("-PU")
                elif nuevocolor == "amarillo":
                    sku.append("-YE")
                if edad == "adultos":
                    sku = join(sku)
                    print(f"{sku}67")
                    print(f"{sku}89")
                    print(f"{sku}01")
                    print(f"{sku}23")
                    print(f"{sku}45")
                    print("Barcodes: " + "\n")
                    print(random.randint(1000000000000, 9999999999999))
                    print(random.randint(1000000000000, 9999999999999))
                    print(random.randint(1000000000000, 9999999999999))
                    print(random.randint(1000000000000, 9999999999999))
                    print(random.randint(1000000000000, 9999999999999))
                elif edad == "niños":
                    sku = join(sku)
                    print(f"{sku}14")
                    print(f"{sku}15")
                    print(f"{sku}16")
                    print(f"{sku}17")
                    print(f"{sku}18")
                    print(f"{sku}19")
                    print(f"{sku}20")
                    print(f"{sku}21")
                    print(f"{sku}22")
                    print("Barcodes:" + "\n")
                    print(random.randint(1000000000000, 9999999999999))
                    print(random.randint(1000000000000, 9999999999999))
                    print(random.randint(1000000000000, 9999999999999))
                    print(random.randint(1000000000000, 9999999999999))
                    print(random.randint(1000000000000, 9999999999999))
                    print(random.randint(1000000000000, 9999999999999))
                    print(random.randint(1000000000000, 9999999999999))
                    print(random.randint(1000000000000, 9999999999999))
                    print(random.randint(1000000000000, 9999999999999))
        elif modelo == "noel":
            sku.append("-CHRMAS")
            edad = input("¿Este producto es para adultos o niños? (selciona *adultos*, *niños*) ")
            contadorColor = int(input("¿Cuantos colores tiene este producto? "))
            for i in range(contadorColor):
                sku = "SHAR-CHRMAS"
                sku = list(sku)
                nuevocolor = input("Color ")
                if nuevocolor == "azul":
                    sku.append("-BL")
                elif nuevocolor == "gris":
                    sku.append("-GR")
                elif nuevocolor == "carbon":
                    sku.append("-BK")
                elif nuevocolor == "beige":
                    sku.append("-PA")
                elif nuevocolor == "rosa":
                    sku.append("-PK")
                elif nuevocolor == "verde":
                    sku.append("-GN")
                elif nuevocolor == "naranja":
                    sku.append("-OR")
                elif nuevocolor == "rojo":
                    sku.append("-RD")
                elif nuevocolor == "blanco":
                    sku.append("-WH")
                elif nuevocolor == "morado":
                    sku.append("-PU")
                elif nuevocolor == "amarillo":
                    sku.append("-YE")
                if edad == "adultos":
                    sku = join(sku)
                    print(f"{sku}67")
                    print(f"{sku}89")
                    print(f"{sku}01")
                    print(f"{sku}23")
                    print(f"{sku}45")
                    print("Barcodes: " + "\n")
                    print(random.randint(1000000000000, 9999999999999))
                    print(random.randint(1000000000000, 9999999999999))
                    print(random.randint(1000000000000, 9999999999999))
                    print(random.randint(1000000000000, 9999999999999))
                    print(random.randint(1000000000000, 9999999999999))
                elif edad == "niños":
                    sku = join(sku)
                    print(f"{sku}14")
                    print(f"{sku}15")
                    print(f"{sku}16")
                    print(f"{sku}17")
                    print(f"{sku}18")
                    print(f"{sku}19")
                    print(f"{sku}20")
                    print(f"{sku}21")
                    print(f"{sku}22")
                    print("Barcodes:" + "\n")
                    print(random.randint(1000000000000, 9999999999999))
                    print(random.randint(1000000000000, 9999999999999))
                    print(random.randint(1000000000000, 9999999999999))
                    print(random.randint(1000000000000, 9999999999999))
                    print(random.randint(1000000000000, 9999999999999))
                    print(random.randint(1000000000000, 9999999999999))
                    print(random.randint(1000000000000, 9999999999999))
                    print(random.randint(1000000000000, 9999999999999))
                    print(random.randint(1000000000000, 9999999999999))
        elif modelo == "niño agarre":
            sku.append("-CLAGAK")
            edad = input("¿Este producto es para adultos o niños? (selciona *adultos*, *niños*) ")
            contadorColor = int(input("¿Cuantos colores tiene este producto? "))
            for i in range(contadorColor):
                sku = "SHAR-CLAGAK"
                sku = list(sku)
                nuevocolor = input("Color ")
                if nuevocolor == "azul":
                    sku.append("-BL")
                elif nuevocolor == "gris":
                    sku.append("-GR")
                elif nuevocolor == "carbon":
                    sku.append("-BK")
                elif nuevocolor == "beige":
                    sku.append("-PA")
                elif nuevocolor == "rosa":
                    sku.append("-PK")
                elif nuevocolor == "verde":
                    sku.append("-GN")
                elif nuevocolor == "naranja":
                    sku.append("-OR")
                elif nuevocolor == "rojo":
                    sku.append("-RD")
                elif nuevocolor == "blanco":
                    sku.append("-WH")
                elif nuevocolor == "morado":
                    sku.append("-PU")
                elif nuevocolor == "amarillo":
                    sku.append("-YE")
                if edad == "adultos":
                    sku = join(sku)
                    print(f"{sku}67")
                    print(f"{sku}89")
                    print(f"{sku}01")
                    print(f"{sku}23")
                    print(f"{sku}45")
                    print("Barcodes: " + "\n")
                    print(random.randint(1000000000000, 9999999999999))
                    print(random.randint(1000000000000, 9999999999999))
                    print(random.randint(1000000000000, 9999999999999))
                    print(random.randint(1000000000000, 9999999999999))
                    print(random.randint(1000000000000, 9999999999999))
                elif edad == "niños":
                    sku = join(sku)
                    print(f"{sku}14")
                    print(f"{sku}15")
                    print(f"{sku}16")
                    print(f"{sku}17")
                    print(f"{sku}18")
                    print(f"{sku}19")
                    print(f"{sku}20")
                    print(f"{sku}21")
                    print(f"{sku}22")
                    print("Barcodes:" + "\n")
                    print(random.randint(1000000000000, 9999999999999))
                    print(random.randint(1000000000000, 9999999999999))
                    print(random.randint(1000000000000, 9999999999999))
                    print(random.randint(1000000000000, 9999999999999))
                    print(random.randint(1000000000000, 9999999999999))
                    print(random.randint(1000000000000, 9999999999999))
                    print(random.randint(1000000000000, 9999999999999))
                    print(random.randint(1000000000000, 9999999999999))
                    print(random.randint(1000000000000, 9999999999999))
        elif modelo == "helado":
            sku.append("-HELADO")
            edad = input("¿Este producto es para adultos o niños? (selciona *adultos*, *niños*) ")
            contadorColor = int(input("¿Cuantos colores tiene este producto? "))
            for i in range(contadorColor):
                sku = "SHAR-HELADO"
                sku = list(sku)
                nuevocolor = input("Color ")
                if nuevocolor == "azul":
                    sku.append("-BL")
                elif nuevocolor == "gris":
                    sku.append("-GR")
                elif nuevocolor == "carbon":
                    sku.append("-BK")
                elif nuevocolor == "beige":
                    sku.append("-PA")
                elif nuevocolor == "rosa":
                    sku.append("-PK")
                elif nuevocolor == "verde":
                    sku.append("-GN")
                elif nuevocolor == "naranja":
                    sku.append("-OR")
                elif nuevocolor == "rojo":
                    sku.append("-RD")
                elif nuevocolor == "blanco":
                    sku.append("-WH")
                elif nuevocolor == "morado":
                    sku.append("-PU")
                elif nuevocolor == "amarillo":
                    sku.append("-YE")
                if edad == "adultos":
                    sku = join(sku)
                    print(f"{sku}67")
                    print(f"{sku}89")
                    print(f"{sku}01")
                    print(f"{sku}23")
                    print(f"{sku}45")
                    print("Barcodes: " + "\n")
                    print(random.randint(1000000000000, 9999999999999))
                    print(random.randint(1000000000000, 9999999999999))
                    print(random.randint(1000000000000, 9999999999999))
                    print(random.randint(1000000000000, 9999999999999))
                    print(random.randint(1000000000000, 9999999999999))
                elif edad == "niños":
                    sku = join(sku)
                    print(f"{sku}14")
                    print(f"{sku}15")
                    print(f"{sku}16")
                    print(f"{sku}17")
                    print(f"{sku}18")
                    print(f"{sku}19")
                    print(f"{sku}20")
                    print(f"{sku}21")
                    print(f"{sku}22")
                    print("Barcodes:" + "\n")
                    print(random.randint(1000000000000, 9999999999999))
                    print(random.randint(1000000000000, 9999999999999))
                    print(random.randint(1000000000000, 9999999999999))
                    print(random.randint(1000000000000, 9999999999999))
                    print(random.randint(1000000000000, 9999999999999))
                    print(random.randint(1000000000000, 9999999999999))
                    print(random.randint(1000000000000, 9999999999999))
                    print(random.randint(1000000000000, 9999999999999))
                    print(random.randint(1000000000000, 9999999999999))
        elif modelo == "degradado":
            sku.append("-DEGR")
            edad = input("¿Este producto es para adultos o niños? (selciona *adultos*, *niños*) ")
            contadorColor = int(input("¿Cuantos colores tiene este producto? "))
            for i in range(contadorColor):
                sku = "SHAR-DEGR"
                sku = list(sku)
                cambioColor = input("¿De que color a que color se degrada? ")
                if cambioColor == "carbon-verde":
                    sku.append("BK-GR")
                elif cambioColor == "blanco-azul":
                    sku.append("WH-BL")
                elif cambioColor == "rosa-blanco":
                    sku.append("PK-WH")
                elif cambioColor == "rosa-azul":
                    sku.append("PK-BL")
                if edad == "adultos":
                    sku = join(sku)
                    print(f"{sku}67")
                    print(f"{sku}89")
                    print(f"{sku}01")
                    print(f"{sku}23")
                    print(f"{sku}45")
                    print("Barcodes: " + "\n")
                    print(random.randint(1000000000000, 9999999999999))
                    print(random.randint(1000000000000, 9999999999999))
                    print(random.randint(1000000000000, 9999999999999))
                    print(random.randint(1000000000000, 9999999999999))
                    print(random.randint(1000000000000, 9999999999999))
                elif edad == "niños":
                    sku = join(sku)
                    print(f"{sku}14")
                    print(f"{sku}15")
                    print(f"{sku}16")
                    print(f"{sku}17")
                    print(f"{sku}18")
                    print(f"{sku}19")
                    print(f"{sku}20")
                    print(f"{sku}21")
                    print(f"{sku}22")
                    print("Barcodes:" + "\n")
                    print(random.randint(1000000000000, 9999999999999))
                    print(random.randint(1000000000000, 9999999999999))
                    print(random.randint(1000000000000, 9999999999999))
                    print(random.randint(1000000000000, 9999999999999))
                    print(random.randint(1000000000000, 9999999999999))
                    print(random.randint(1000000000000, 9999999999999))
                    print(random.randint(1000000000000, 9999999999999))
                    print(random.randint(1000000000000, 9999999999999))
                    print(random.randint(1000000000000, 9999999999999))
        elif modelo == "salpicadas":
            sku.append("-DOTS")
            edad = input("¿Este producto es para adultos o niños? (selciona *adultos*, *niños*) ")
            contadorColor = int(input("¿Cuantos colores tiene este producto? "))
            for i in range(contadorColor):
                sku = "SHAR-DOTS"
                sku = list(sku)
                nuevocolor = input("Color ")
                if nuevocolor == "azul":
                    sku.append("-BL")
                elif nuevocolor == "gris":
                    sku.append("-GR")
                elif nuevocolor == "carbon":
                    sku.append("-BK")
                elif nuevocolor == "beige":
                    sku.append("-PA")
                elif nuevocolor == "rosa":
                    sku.append("-PK")
                elif nuevocolor == "verde":
                    sku.append("-GN")
                elif nuevocolor == "naranja":
                    sku.append("-OR")
                elif nuevocolor == "rojo":
                    sku.append("-RD")
                elif nuevocolor == "blanco":
                    sku.append("-WH")
                elif nuevocolor == "morado":
                    sku.append("-PU")
                elif nuevocolor == "amarillo":
                    sku.append("-YE")
                if edad == "adultos":
                    sku = join(sku)
                    print(f"{sku}67")
                    print(f"{sku}89")
                    print(f"{sku}01")
                    print(f"{sku}23")
                    print(f"{sku}45")
                    print("Barcodes: " + "\n")
                    print(random.randint(1000000000000, 9999999999999))
                    print(random.randint(1000000000000, 9999999999999))
                    print(random.randint(1000000000000, 9999999999999))
                    print(random.randint(1000000000000, 9999999999999))
                    print(random.randint(1000000000000, 9999999999999))
                elif edad == "niños":
                    sku = join(sku)
                    print(f"{sku}14")
                    print(f"{sku}15")
                    print(f"{sku}16")
                    print(f"{sku}17")
                    print(f"{sku}18")
                    print(f"{sku}19")
                    print(f"{sku}20")
                    print(f"{sku}21")
                    print(f"{sku}22")
                    print("Barcodes:" + "\n")
                    print(random.randint(1000000000000, 9999999999999))
                    print(random.randint(1000000000000, 9999999999999))
                    print(random.randint(1000000000000, 9999999999999))
                    print(random.randint(1000000000000, 9999999999999))
                    print(random.randint(1000000000000, 9999999999999))
                    print(random.randint(1000000000000, 9999999999999))
                    print(random.randint(1000000000000, 9999999999999))
                    print(random.randint(1000000000000, 9999999999999))
                    print(random.randint(1000000000000, 9999999999999))
        elif modelo == "abstractas":
            sku.append("-ABSTRA")
            edad = input("¿Este producto es para adultos o niños? (selciona *adultos*, *niños*) ")
            contadorColor = int(input("¿Cuantos colores tiene este producto? "))
            for i in range(contadorColor):
                sku = "SHAR-ABSTRA"
                sku = list(sku)
                nuevocolor = input("Color ")
                if nuevocolor == "azul":
                    sku.append("-BL")
                elif nuevocolor == "gris":
                    sku.append("-GR")
                elif nuevocolor == "carbon":
                    sku.append("-BK")
                elif nuevocolor == "beige":
                    sku.append("-PA")
                elif nuevocolor == "rosa":
                    sku.append("-PK")
                elif nuevocolor == "verde":
                    sku.append("-GN")
                elif nuevocolor == "naranja":
                    sku.append("-OR")
                elif nuevocolor == "rojo":
                    sku.append("-RD")
                elif nuevocolor == "blanco":
                    sku.append("-WH")
                elif nuevocolor == "morado":
                    sku.append("-PU")
                elif nuevocolor == "amarillo":
                    sku.append("-YE")
                if edad == "adultos":
                    sku = join(sku)
                    print(f"{sku}67")
                    print(f"{sku}89")
                    print(f"{sku}01")
                    print(f"{sku}23")
                    print(f"{sku}45")
                    print("Barcodes: " + "\n")
                    print(random.randint(1000000000000, 9999999999999))
                    print(random.randint(1000000000000, 9999999999999))
                    print(random.randint(1000000000000, 9999999999999))
                    print(random.randint(1000000000000, 9999999999999))
                    print(random.randint(1000000000000, 9999999999999))
                elif edad == "niños":
                    sku = join(sku)
                    print(f"{sku}14")
                    print(f"{sku}15")
                    print(f"{sku}16")
                    print(f"{sku}17")
                    print(f"{sku}18")
                    print(f"{sku}19")
                    print(f"{sku}20")
                    print(f"{sku}21")
                    print(f"{sku}22")
                    print("Barcodes:" + "\n")
                    print(random.randint(1000000000000, 9999999999999))
                    print(random.randint(1000000000000, 9999999999999))
                    print(random.randint(1000000000000, 9999999999999))
                    print(random.randint(1000000000000, 9999999999999))
                    print(random.randint(1000000000000, 9999999999999))
                    print(random.randint(1000000000000, 9999999999999))
                    print(random.randint(1000000000000, 9999999999999))
                    print(random.randint(1000000000000, 9999999999999))
                    print(random.randint(1000000000000, 9999999999999))
        elif modelo == "originales":
            sku.append("-CLASAD")
            edad = input("¿Este producto es para adultos o niños? (selciona *adultos*, *niños*) ")
            contadorColor = int(input("¿Cuantos colores tiene este producto? "))
            for i in range(contadorColor):
                sku = "SHAR-CLASAD"
                sku = list(sku)
                nuevocolor = input("Color ")
                if nuevocolor == "azul":
                    sku.append("-BL")
                elif nuevocolor == "gris":
                    sku.append("-GR")
                elif nuevocolor == "carbon":
                    sku.append("-BK")
                elif nuevocolor == "beige":
                    sku.append("-PA")
                elif nuevocolor == "rosa":
                    sku.append("-PK")
                elif nuevocolor == "verde":
                    sku.append("-GN")
                elif nuevocolor == "naranja":
                    sku.append("-OR")
                elif nuevocolor == "rojo":
                    sku.append("-RD")
                elif nuevocolor == "blanco":
                    sku.append("-WH")
                elif nuevocolor == "morado":
                    sku.append("-PU")
                elif nuevocolor == "amarillo":
                    sku.append("-YE")
                if edad == "adultos":
                    sku = join(sku)
                    print(f"{sku}67")
                    print(f"{sku}89")
                    print(f"{sku}01")
                    print(f"{sku}23")
                    print(f"{sku}45")
                    print("Barcodes: " + "\n")
                    print(random.randint(1000000000000, 9999999999999))
                    print(random.randint(1000000000000, 9999999999999))
                    print(random.randint(1000000000000, 9999999999999))
                    print(random.randint(1000000000000, 9999999999999))
                    print(random.randint(1000000000000, 9999999999999))
                elif edad == "niños":
                    sku = join(sku)
                    print(f"{sku}14")
                    print(f"{sku}15")
                    print(f"{sku}16")
                    print(f"{sku}17")
                    print(f"{sku}18")
                    print(f"{sku}19")
                    print(f"{sku}20")
                    print(f"{sku}21")
                    print(f"{sku}22")
                    print("Barcodes:" + "\n")
                    print(random.randint(1000000000000, 9999999999999))
                    print(random.randint(1000000000000, 9999999999999))
                    print(random.randint(1000000000000, 9999999999999))
                    print(random.randint(1000000000000, 9999999999999))
                    print(random.randint(1000000000000, 9999999999999))
                    print(random.randint(1000000000000, 9999999999999))
                    print(random.randint(1000000000000, 9999999999999))
                    print(random.randint(1000000000000, 9999999999999))
                    print(random.randint(1000000000000, 9999999999999))
        elif modelo == "pirata":
            sku.append("-PIRATA")
            edad = input("¿Este producto es para adultos o niños? (selciona *adultos*, *niños*) ")
            contadorColor = int(input("¿Cuantos colores tiene este producto? "))
            for i in range(contadorColor):
                sku = "SHAR-PIRATA"
                sku = list(sku)
                nuevocolor = input("Color ")
                if nuevocolor == "azul":
                    sku.append("-BL")
                elif nuevocolor == "gris":
                    sku.append("-GR")
                elif nuevocolor == "carbon":
                    sku.append("-BK")
                elif nuevocolor == "beige":
                    sku.append("-PA")
                elif nuevocolor == "rosa":
                    sku.append("-PK")
                elif nuevocolor == "verde":
                    sku.append("-GN")
                elif nuevocolor == "naranja":
                    sku.append("-OR")
                elif nuevocolor == "rojo":
                    sku.append("-RD")
                elif nuevocolor == "blanco":
                    sku.append("-WH")
                elif nuevocolor == "morado":
                    sku.append("-PU")
                elif nuevocolor == "amarillo":
                    sku.append("-YE")
                if edad == "adultos":
                    sku = join(sku)
                    print(f"{sku}67")
                    print(f"{sku}89")
                    print(f"{sku}01")
                    print(f"{sku}23")
                    print(f"{sku}45")
                    print("Barcodes: " + "\n")
                    print(random.randint(1000000000000, 9999999999999))
                    print(random.randint(1000000000000, 9999999999999))
                    print(random.randint(1000000000000, 9999999999999))
                    print(random.randint(1000000000000, 9999999999999))
                    print(random.randint(1000000000000, 9999999999999))
                elif edad == "niños":
                    sku = join(sku)
                    print(f"{sku}14")
                    print(f"{sku}15")
                    print(f"{sku}16")
                    print(f"{sku}17")
                    print(f"{sku}18")
                    print(f"{sku}19")
                    print(f"{sku}20")
                    print(f"{sku}21")
                    print(f"{sku}22")
                    print("Barcodes:" + "\n")
                    print(random.randint(1000000000000, 9999999999999))
                    print(random.randint(1000000000000, 9999999999999))
                    print(random.randint(1000000000000, 9999999999999))
                    print(random.randint(1000000000000, 9999999999999))
                    print(random.randint(1000000000000, 9999999999999))
                    print(random.randint(1000000000000, 9999999999999))
                    print(random.randint(1000000000000, 9999999999999))
                    print(random.randint(1000000000000, 9999999999999))
                    print(random.randint(1000000000000, 9999999999999))
        elif modelo == "retro":
            sku.append("-SALPICA")
            edad = input("¿Este producto es para adultos o niños? (selciona *adultos*, *niños*) ")
            contadorColor = int(input("¿Cuantos colores tiene este producto? "))
            for i in range(contadorColor):
                sku = "SHAR-SALPICA"
                sku = list(sku)
                nuevocolor = input("Color ")
                if nuevocolor == "azul":
                    sku.append("-BL")
                elif nuevocolor == "gris":
                    sku.append("-GR")
                elif nuevocolor == "carbon":
                    sku.append("-BK")
                elif nuevocolor == "beige":
                    sku.append("-PA")
                elif nuevocolor == "rosa":
                    sku.append("-PK")
                elif nuevocolor == "verde":
                    sku.append("-GN")
                elif nuevocolor == "naranja":
                    sku.append("-OR")
                elif nuevocolor == "rojo":
                    sku.append("-RD")
                elif nuevocolor == "blanco":
                    sku.append("-WH")
                elif nuevocolor == "morado":
                    sku.append("-PU")
                elif nuevocolor == "amarillo":
                    sku.append("-YE")
                if edad == "adultos":
                    sku = join(sku)
                    print(f"{sku}67")
                    print(f"{sku}89")
                    print(f"{sku}01")
                    print(f"{sku}23")
                    print(f"{sku}45")
                    print("Barcodes: " + "\n")
                    print(random.randint(1000000000000, 9999999999999))
                    print(random.randint(1000000000000, 9999999999999))
                    print(random.randint(1000000000000, 9999999999999))
                    print(random.randint(1000000000000, 9999999999999))
                    print(random.randint(1000000000000, 9999999999999))
                elif edad == "niños":
                    sku = join(sku)
                    print(f"{sku}14")
                    print(f"{sku}15")
                    print(f"{sku}16")
                    print(f"{sku}17")
                    print(f"{sku}18")
                    print(f"{sku}19")
                    print(f"{sku}20")
                    print(f"{sku}21")
                    print(f"{sku}22")
                    print("Barcodes:" + "\n")
                    print(random.randint(1000000000000, 9999999999999))
                    print(random.randint(1000000000000, 9999999999999))
                    print(random.randint(1000000000000, 9999999999999))
                    print(random.randint(1000000000000, 9999999999999))
                    print(random.randint(1000000000000, 9999999999999))
                    print(random.randint(1000000000000, 9999999999999))
                    print(random.randint(1000000000000, 9999999999999))
                    print(random.randint(1000000000000, 9999999999999))
                    print(random.randint(1000000000000, 9999999999999))
    else:
        if modelo != "invierno max" and modelo != "invierno adulto" and modelo != "invierno niño" and modelo != "botas" and modelo != "fantasma" and modelo != "noel" and modelo != "niño agarre" and modelo != "helado" and modelo != "degradado" and modelo != "salpicadas" and modelo != "abstractas" and modelo != "originales" and modelo != "pirata" and modelo != "retro":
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
    if usar == "si":
        x = True
    else:
        x = False
