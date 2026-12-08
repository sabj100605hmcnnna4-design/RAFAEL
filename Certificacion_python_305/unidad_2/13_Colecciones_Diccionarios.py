#Creando un diccionario en python
persona={
    "nombre":"Sofia",
    "edad":28,
    "profesion":"Ingeneria",
    "estudiante":False
}
print(persona)
#Accediendo a un valor en espesifico
print(persona["profesion"])
#Se puede usar el metodo .get()
#Es util porque no da error si la clave no existe
print(persona.get("edad"))
#Modificar un valor existente
persona["edad"]=29
print(persona.get("edad"))
#Agregar un par (clave:valor)
persona["ciudad"]="San pepe ranch"
print(persona)
#Recorrer un diccionario con un bucle
for clave,valor in persona.items():
    print(f"{clave}:{valor}")