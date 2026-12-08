def repartir(total, texto):
    try:
        return total / int(texto)
    except ValueError as error:
        print(f"Escribe un entero ({error})")
    except ZeroDivisionError:
        print("Debe haber al menos una persona")
    return None

# Caso 1: repartir(20, "5")
# Devuelve: 4.0
# Excepción: Ninguna (la conversión y la división son válidas)
print(repartir(20, "5"))

# Caso 2: repartir(20, "0")
# Devuelve: None (e imprime "Debe haber al menos una persona")
# Excepción: ZeroDivisionError
print(repartir(20, "0"))

# Caso 3: repartir(20, "5.5")
# Devuelve: None (e imprime "Escribe un entero (invalid literal for int() with base 10: '5.5')")
# Excepción: ValueError (int() no acepta decimales en formato texto)
print(repartir(20, "5.5"))
