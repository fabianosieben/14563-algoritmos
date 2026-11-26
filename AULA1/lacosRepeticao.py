print("-"* 36) 
print("| exercicios de laços de repetiçao |")
print("-"* 36)

print("\nlaço for/para\n")

for i in range (10):
    print(f"{i+1}ª volta!")




print("\nlaços de repetição condicionais \n") 
print("- laço while/enquanto -")
op1 = 0
while op1 == 0: # primeiro testa depois faz 
    print("para saltar para o do while digite 1 ou 0 para continuar")
    op1 = int(input("digite 0 ou 1 :"))





print("- laço while/enquanto -") # este laço faz depois testa 
while True:
    print("para encerrar o exercicico digite 1 ou 0 para continuar")
    op2 = int(input("digite 0 ou 1 :"))
    if op2 == 0:
        continue
    else:
        print("\nexercicio de laços encerrado pelo user !")
        break




