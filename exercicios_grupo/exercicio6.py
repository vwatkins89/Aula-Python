nome = input("Digite seu nome: ")
idade = float(input("Digite sua idade: "))

if idade < 10:
    print("Escolinha")
elif idade <= 17:
    print("Categorias de Base")
elif idade <= 40:
    print("Categoria Profissional")
else:
    print("Categoria Master")