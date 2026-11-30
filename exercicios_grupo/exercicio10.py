peso = float(input("Digite o peso: "))
altura = float(input("Digite a altura: "))
imc = peso / (altura ** 2)
if imc < 18.5:
    print("Abaixo do peso")
elif imc < 25:
    print("Peso normal")
elif imc < 30:
    print("Excesso de peso ")
elif imc < 35:
    print("Obesidade classe I")
elif imc < 40:
    print("Obesidade classe II")
else:
    print("Obesidade classe III")