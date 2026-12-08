# Abrimos el archivo en modo escritura y escribimos dos nombres
with open("asistentes.txt", "w", encoding="utf-8") as archivo:
    archivo.write("Ana\nLuis\n")

# Agrega una línea sin sobrescribir el contenido
with open("asistentes.txt", "a", encoding="utf-8") as archivo:
    archivo.write("Marta\n")

# Abrimos el archivo en modo lectura y leemos su contenido
with open("asistentes.txt", "r", encoding="utf-8") as archivo:
    # Leemos el contenido del archivo y lo mostramos en pantalla
    for linea in archivo:
        print(linea.rstrip("\n"))