texto= input("Divisor de 12:")
try:
    print(12 / int(texto))
except ValueError:
    print("Escribe un entero")
except ZeroDivisionError:
    print("El divisor debe de ser diferente a 0")