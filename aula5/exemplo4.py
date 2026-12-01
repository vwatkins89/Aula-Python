senha=""
tentativa=0

while senha != "123" and tentativa < 3:
    senha=input("Digite a senha: ")
    tentativa += 1
if senha == "123":
    print("Acesso permitido!")
else:
    print("Acesso negado!")