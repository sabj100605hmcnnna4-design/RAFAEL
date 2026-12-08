#Defenir texto base con {}
plantilla="{}|Subtotal|{:.2f}"
cliente="Lui"
subtotal=300.60
expresion=plantilla.format(cliente,subtotal)
print(expresion)