"""Eliminar un borrafo y avisar si el archivo no existe"""
import os #permite eliminar un archivo con os.remove()
try:
    #buscar el archivo en la carpeta de asistentes e intentar eliminarlo
    os.remove("asistentes.txt")
except FileExistsError:
    #Si python no encuentra el archivo, muestra este aviso
    print("El archivo ya no existe")