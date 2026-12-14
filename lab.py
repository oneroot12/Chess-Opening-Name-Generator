import random

nombres = []
dictionary = {}
apertura = []
primeras_letras = []
archivos = []


def recolectar_archivos():
    archivo1 = open("a.tsv.txt", encoding="utf-8")
    archivo2 = open("b.tsv.txt", encoding="utf-8")
    archivo3 = open("c.tsv.txt", encoding="utf-8")
    archivo4 = open("d.tsv.txt", encoding="utf-8")
    archivo5 = open("e.tsv.txt", encoding="utf-8")
    archivos.append(archivo1)
    archivos.append(archivo2)
    archivos.append(archivo3)
    archivos.append(archivo4)
    archivos.append(archivo5)


recolectar_archivos()


def recolectar_nombres():
    for archivo in archivos:
        lineas = archivo.readlines()
        for linea in lineas[1:]:
            partes = linea.split("\t")
            nombre = partes[1]
            if nombre not in nombres:
                nombres.append(nombre)


recolectar_nombres()


def recolectar_letras():
    for nombre in nombres:
        letra = nombre[:2]
        primeras_letras.append(letra)


recolectar_letras()


def tokenizar():
    for nombre in nombres:
        for i in range(len(nombre) - 2):
            if nombre[i: i + 2] not in dictionary:
                dictionary[nombre[i: i + 2]] = [nombre[i + 2]]
            elif nombre[i: i + 2] in dictionary:
                dictionary[nombre[i: i + 2]].append(nombre[i + 2])

        if nombre[-2:] not in dictionary:
            dictionary[nombre[-2:]] = ["FIN"]
        elif nombre[-2:] in dictionary:
            dictionary[nombre[-2:]].append("FIN")


tokenizar()


def generar():
    primera_letra = random.choice(primeras_letras)
    frase = primera_letra
    while "FIN" not in frase:
        proxima_letra = random.choice(dictionary[frase[-2:]])
        if proxima_letra == "FIN":
            break
        else:
            frase = frase + proxima_letra
    print(frase)


generar()
