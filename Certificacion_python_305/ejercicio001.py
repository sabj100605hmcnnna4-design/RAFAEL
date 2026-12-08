import io
with io.StringIO() as registro:
    registro.write("Ana/n")
    registro.write("Luis/n")
    registro.seek(0)
    contenido=registro.read()
with io.open("asistencia_io.txt","w", enconding="utf-8")as archivo:
    archivo.write(contenido)
print(contenido, end="")