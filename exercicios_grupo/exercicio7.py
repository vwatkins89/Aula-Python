paes = float(input("Digite a quantidade de pães: "))
broas = float(input("Digite a quantidade de broas: "))
valor_paes = paes * 0.50
valor_broas = broas * 5
soma = valor_paes + valor_broas
porcentagem_total = soma * 0.10
total_arrecadado = soma
valor_poupanca = soma * 0.10
print(f"Total arrecadado: R$ {total_arrecadado:.2f}")
print(f"Valor a ser guardado na poupança: R$ {valor_poupanca:.2f}")