
#02 Criar novo arquivo exercLacoWhile.py
#Criar algoritmo que leia um numero inteiro, enquanto este 
# numero == impar leia novamente e só encerra quando o numero for Par.


print("---leitor numero par---")

numero = int(input("Digite um número inteiro: "))


while numero % 2 != 0:

    print(f"Número {numero} é ímpar! Tente novamente.")
    numero = int(input("Digite um número inteiro: "))

else:
    print(f"O numero {numero} é par. Encerrado. ")
        
   



    










#05 - exercLacoWhile2.py
# Enunciado
# Crie um algoritmo que solicite um número inteiro positivo ao usuário.
# Enquanto o usuário informar um número negativo, o sistema deve solicitar novamente.
# Quando um número positivo for informado, exiba sua tabuada de 1 a 10.
# exercLacoWhile2.py

#06 - exercLacoDoWhile2.py
# Enunciado
# Crie um algoritmo que solicite usuário e senha.
# O sistema só permitirá acesso quando:
# Usuário = "admin"
# Senha = "1234"
# Enquanto algum dos dados estiver incorreto, solicite novamente.
# Ao acertar, exiba a mensagem:
# "Login realizado com sucesso!"
# exercLacoDoWhile2.py




