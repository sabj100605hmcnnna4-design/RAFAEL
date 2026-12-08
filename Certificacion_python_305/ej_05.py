entradas = ("12", "doce", "0", "101", "25", " 8 ", "3.5", "1", "100")
total_piezas = 0
entradas_aceptadas = 0

for texto in entradas:
    print(f"Entrada: {texto}")
    try:
        numero = int(texto)
        if 1 <= numero <= 100:
            print("Aceptada")
            total_piezas += numero
            entradas_aceptadas += 1
        else:
            print("Rechazada por cantidad fuera de rango")
    except ValueError:
        print("Rechazada por formato")
    finally:
        print("Fin del intento")

print(f"Total de piezas: {total_piezas}")
print(f"Entradas aceptadas: {entradas_aceptadas}")
