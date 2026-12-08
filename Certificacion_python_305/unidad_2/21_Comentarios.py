def costo_envio(subtotal):
    #La programacion aplica desde 500 pesos
    if subtotal >=500:
        return 0
    return 80
#Casos justos debajo y el limite
print(costo_envio(499))
print(costo_envio(500))