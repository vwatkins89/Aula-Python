numero1 = float(input("Digite um número: "))
numero2 = float(input("Digite outro número: "))
numero3 = float(input("Digite mais um número: "))
numero4 = float(input("Digite o último número: "))

media = (numero1 + numero2 + numero3 + numero4) / 4

if media > 7:
    print("Aprovado")
elif media < 7:
    print("Reprovado")