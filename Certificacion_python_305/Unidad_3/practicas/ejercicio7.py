"""Demuestra como crear, verificar y eliminar un archivo de prueba."""
import os
from tempfile import TemporaryDirectory
# Crea una carpeta temporal que se limpia al salir del bloque with.
with TemporaryDirectory() as carpeta:
    # Construye la ruta de borrador.txt dentro de la carpeta temporal1.
    ruta = os.path.join(carpeta, "borrador.txt")

    # El modo "x" crea un archivo nuevo y evita sobrescribir uno existente.
    with open(ruta, "x", encoding="utf-8") as archivo:
        archivo.write("Prueba de eliminacion\n")

        #exists () comprueba si la ruta existe e isfile() si es un archivo.
        print("Existente:", os.path.exists(ruta))
        print("el archivo:", os.path.isfile(ruta))

        #bloque with de open() ya cerro el archivo.Ahora se puede eliminar
        os.remove(ruta)
        print("existe desoues:", os.path.exists(ruta))