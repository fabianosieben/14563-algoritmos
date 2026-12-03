#06 - exercLacoDoWhile2.py
# Enunciado
# Crie um algoritmo que solicite usuário e senha.
# O sistema só permitirá acesso quando:
# Usuário = "admin"
# Senha = "1234"
# Enquanto algum dos dados estiver incorreto, solicite novamente.
# Ao acertar, exiba a mensagem:
# "Login realizado com sucesso!"




print("-"*14)
print("|---login ---|")
print("-"*14)



while True:
    usuario = input(" digite o usuario : ")
    senha = input("digite a senha :")

    if usuario == "admin" and senha == "1234":
        print("Login realizado com sucesso!")
        break
    else:
        print("usuario ou senha incorreta ")
       










# segunda tentativa 

# print("-"*14)
# print("|---login ---|")
# print("-"*14)



# while True:
#     usuario = input(" digite o usuario : ")
#     senha = input("digite a senha :")

#     if usuario == "admin" and senha == "1234":
#         print("Login realizado com sucesso!")
#         break
#     else:
#         print("usuario ou senha incorreta ")
       











# primeira tentativa

# print("-"*14)
# print ("|---login ---|")
# print("-"*14)



# while True:
#     usuario = input(" digite o usuario : ")

#     if usuario =="admin" :
#         print ("liberado")
#         break
#     else:
#         print("usuario errado")
       
# while True :
#     senha = input("digite a senha :")

#     if senha == "1234":
#         print ("Login realizado com sucesso!")
#         break
#     else:
#         print (" senha errada ")
       