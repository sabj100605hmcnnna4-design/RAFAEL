"""GENERANDO UNA EXCEPCION ---AQUI COLOCAR EL NOMBRE COMPLETO DEL ALUMNO--"""
def convertir(texto):
    try:
        return int(texto)
    except ValueError:
        return "Error: No se puede convertir el texto a número entero"

print(convertir("ocho"))
