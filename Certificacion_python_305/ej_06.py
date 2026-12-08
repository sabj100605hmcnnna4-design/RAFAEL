def validar_edad(edad):
    if not 0 <= edad <= 120:
        raise ValueError("La edad debe estar entre 0 y 120")
    return edad

for edad in (0, 120, 121):
    try:
        resultado = validar_edad(edad)
        print(f"Edad {edad} -> Devuelve: {resultado}")
    except ValueError as error:
        print(f"Edad {edad} -> Lanza ValueError: {error}")

# Resumen de resultados:
# validar_edad(0)   -> Devuelve: 0 (límite inferior válido)
# validar_edad(120) -> Devuelve: 120 (límite superior válido)
# validar_edad(121) -> Lanza excepción ValueError: "La edad debe estar entre 0 y 120"
