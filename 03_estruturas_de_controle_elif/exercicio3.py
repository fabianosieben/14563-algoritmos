# Exercício 3  
# Crie um programa que peça ao usuário para digitar um número e uma palavra (string). 
# Compare o número com a string utilizando os operadores == e !=. Converta o número para 
# uma string antes da comparação.

num =int(input("digite um numero: "))
palavra=input("digite a palavra: ")
numtostring=str(num)
if numtostring==palavra :
   print("num e palavra são iguais")
else:
   print("são diferentes ")   


   