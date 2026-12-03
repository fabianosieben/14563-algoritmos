#03 Criar novo arquivo exercLacoDoWhile.py
#Criar algoritmo que leia uma senha, enquanto a senha for != "SenacTech"
# leia novamente a senha, quando acertar exibe msg que acertou a senha.


print("|---LOGIN SENHA---|")

senha = input(" Digite a senha :")

while senha != "SenacTech":

    print("tente novamente :")

    senha = input(" Digite a senha :")
else:
    print("senha correta")