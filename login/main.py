email = "Enzo@gmail.com"
senha = "a101910"

tentativa_senha = input("Qual é seu email?: "), input("Qual é sua senha?: ")
if email and senha == tentativa_senha:
    print("Passou! ")
else:
    print("Tente novamente! ")
