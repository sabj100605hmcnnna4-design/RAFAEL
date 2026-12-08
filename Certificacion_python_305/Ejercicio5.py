"""PEOGRAMA QUE CALCULA EL DOBLE DE UN NUMERO"""
texto = input("Numero entero:")
try:
    numero= int(texto)
except ValueError:
else:
    print(f"El doble es{numero*2}")