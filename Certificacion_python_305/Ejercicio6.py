archivo=open("registro.txt","w",encoding="utf-8")
try:
    archivo.write("Inicio de la secion /n")
finally:
    archivo.close
print(archivo.closed)