def factorial(numero):
    if numero < 0:
        raise ValueError("El numero no debe de ser negativo")
    elif numero==0:
        return 1
    else:
        return numero*factorial(numero)
    factorial(-3)
    print(factorial(0))
    print(factorial(1))