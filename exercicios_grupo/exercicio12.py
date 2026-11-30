numero1 = int(input("Digite o primeiro número: "))
numero2 = int(input("Digite o segundo número: "))
if numero1 == 0 and numero2 == 0:
    print(f"Os dois números são zero.")
elif numero1 == 0 or numero2 == 0:
    print(f"São múltiplos.")
elif numero1 % numero2 == 0:
    print(f"São múltiplos.")
elif numero2 % numero1 == 0:
    print(f"São múltiplos.")
else:
    print(f"Não são múltiplos.")