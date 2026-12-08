import sys
if len(sys.argv) != 3:
    sys.exit("Uso: python practica2.py numero1 numero 2")
numero1= float(sys.argv[1])
numero2= float(sys.argv[2])
resultado = numero1 + numero2
print(f"la suma de {numero1} + {numero2} es {resultado}")