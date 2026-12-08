def costo_boletos(cantidad):
    if cantidad <=0:
        raise ValueError("La cantidad debe de ser positiva")
    return cantidad*60
try:
    print(costo_boletos(0))
except ValueError as error:
    print(error)

costo_boletos(-3)