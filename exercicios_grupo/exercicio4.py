numero1 = float(input("Digite um número: "))
operador = input("Digite um operador (+, -, *, /): ")
numero2 = float(input("Digite outro número: "))
if operador == "+":
    resultado = numero1 + numero2
    print("O resultado da soma é:", resultado)
elif operador == "-":
    resultado = numero1 - numero2
    print("O resultado da subtração é:", resultado)
elif operador == "*":
    resultado = numero1 * numero2
    print("O resultado da multiplicação é:", resultado)
elif operador == "/":
    if numero2 == 0:
        print("Erro: Divisão por zero não é permitida.")
    else:
        resultado = numero1 / numero2
        print("O resultado da divisão é:", resultado)