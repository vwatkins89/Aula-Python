preco_litro = float(input("Digite o preço do litro de combustível: "))
valor_pago = float(input("Digite o valor pago: "))
if preco_litro <= 0:
    print("O preço do litro de combustível deve ser maior que zero.")
else:
    litros_comprados = valor_pago / preco_litro
    print(f"Você abasteceu: {litros_comprados:.2f} litros")