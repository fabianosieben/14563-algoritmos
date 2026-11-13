# Exercício 5  
# Crie um programa que peça ao usuário para digitar duas palavras (strings) e compare-as 
# em ordem alfabética. Exiba qual palavra vem primeiro na ordem alfabética. 

palavra1=input(" Digite uma palavra : ") .strip()
palavra2=input(" Digite outra palvra :") .strip()

if palavra1.lower() < palavra2 .lower():

   print(f"A palavra '{palavra1}'vem primeiro na ordem alfabetica")

elif palavra2.lower() < palavra1.lower():

   print(f"A palavra '{palavra2}' vem primeiro na ordem afabetica")

else:
   print("As duas palavras são iguais na ordem alfabetica ")

