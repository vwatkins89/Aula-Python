horas_normais = float(input("Digite o número de horas trabalhadas no ano: "))
horas_extras = float(input("Digite o número de horas extras trabalhadas no ano: "))

salario_anual = (horas_normais * 10) + (horas_extras * 15)

print(f"Seu salário anual é de: R$ {salario_anual}")