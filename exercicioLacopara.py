# criar algoritimo que leia 3 nomes e imprima todos apos a leitura 

print("|---leitor de nomes---|")

nomes = []

for i in range(3): 

    nome = input(f"Digite seu nome: ")
    nomes.append (nome)
   
print("Nomes :")
print(*nomes, sep="\n")

# EXEMPLOS DE SAIDA

#  1 print("Nomes cadastrados:\n" + "\n".join(nomes))

#  2 print("Nomes cadastrados:")
#    print(*nomes, sep="\n")


# 3 print("\nNomes cadastrados:")
#   for n in nomes:
#     print(f"- {n}")
 