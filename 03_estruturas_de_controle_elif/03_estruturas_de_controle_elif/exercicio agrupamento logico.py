#Exercício 19/11/26

#Desenvolva um programa em Python que solicite o nome de um aluno, 
# #armazene 5 notas em uma lista (vetor) e receba o percentual de frequência do aluno.

# O programa deve:

# Ler o nome do aluno.
# Receber as 5 notas e armazená-las em uma lista.
# Receber a frequência do aluno em percentual.
# Calcular a média das notas.
# Exibir o nome do aluno, a média e a frequência.
# Determinar a situação do aluno conforme as regras:
# Aprovado: média maior ou igual a 7,0 e frequência maior ou igual a 75%;
# Recuperação: média entre 5,0 e 6,9 e frequência maior ou igual a 75%;
# Reprovado por Nota: média menor que 5,0 e frequência maior ou igual a 75%;
# Reprovado por Falta: frequência menor que 75%, independentemente da média.
# Apresentar a situação final do aluno.




print (" ---sistema de notas --- ")
notas = []  # atribui vetor a variavel notas 

nome = input("digite o nome do aluno:") # entrada de valor atraves do console



for i in range(4): # laço de repetiçao 4 voltas 

    nota = float(input (f"digite a {i+1}ª nota: "))
    notas.append( nota ) # add nota ao final do vetor notas 

freq =float (input ("digite a freq. do aluno:"))    

# sum soma notas e len pega o tamanho do vetor
media=sum(notas )  / len (notas)

# avaliar resultado final com media e frequencia 
if media >= 7 and freq >= 75 :
        resultado= "aprovado"
elif freq < 75 :
        resultado = "reprovado por falta " 
else:
    resultado = "reprovado por nota "

print("\n--- resultado final ---")
print(f"aluno : {nome}")
print(f"media :{media:.2f}")
print(f"frequencia : {freq:.1f}%")
print(f"situaçao final : {resultado}")