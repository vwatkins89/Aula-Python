nome = (input("Digite seu nome: "))
idade = float(input("Digite sua idade: "))
if idade > 65:
    print("Fila Preferencial.")
else:
    deficiente = input("Você possui alguma deficiência? (s/n): ")
    if deficiente.lower() == "s":
        print("Fila Preferencial.")      
    else:
        gestante = input("Você é gestante? (s/n): ")
        if gestante.lower() == "s":
            print("Fila Preferencial.")
        else:
            print("Fila Comum.")