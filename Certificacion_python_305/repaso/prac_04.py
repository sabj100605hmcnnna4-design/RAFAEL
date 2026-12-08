def mostrar_temperatura(texto):
    try:
        grados = float(texto)
    except ValueError:
        print("Temperatura inválida")
    else:
        print(f"Temperatura: {grados:.1f} °C")

mostrar_temperatura("22.5")
mostrar_temperatura("frío")

