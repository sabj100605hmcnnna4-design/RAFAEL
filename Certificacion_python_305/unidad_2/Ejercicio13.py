def crear_perfil(nombre,**datos):
    return{"nombre":nombre, **datos}
perfil=crear_perfil("Ana",ciudad="San pepe",nivel="Basico")
print(perfil["nombre"],perfil["ciudad"], perfil["nivel"])
