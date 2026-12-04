# Sistema de notas escolares com menu, cadastro , edição , deleção e listar.

print("-" * 34)
print("|---Sistema de Notas escolares---|")
print("-" * 34)

alunos=[]
alunos.append("FABIANO")
alunos.append("CAIO")
alunos.append("JOÃO")

notas_alunos=[]
notas_alunos.append([7,8,9])  
notas_alunos.append([7,8,9]) 
notas_alunos.append([7,8,9])

def cadastrar():
    aluno = input(" digite o nome do aluno :")
    if aluno.isalpha():
        alunos.append(aluno.upper()) # upper letras maiusculas 
        notas=[]
        for i in range (3):
            nota=float(input(f"digite a {i+1}ª nota :"))
            notas.append(nota)
        notas_alunos.append(notas)
    else:
        print("era esperado um numero !")

def listar ():
    if len (alunos)==0:
        print ("alunos não cadastrados")
        return
    else:
        for i in range(len(alunos)):
            print(f"{i+1}º - {alunos[i]}")
            print(f"notas:{notas_alunos[i]}")
            for j in range(3):
                print(f"{j+1}ª nota: {notas_alunos[i][j]}")
            media = sum(notas_alunos[i])/3
            print(f"sua media foi: {media :.2f}")
            if media >= 7:
                print("situação aprovado ")
            else:
                print("situção : reprovado ")
                


def ordenar ():
    if len (alunos)==0: # se lista estiver vazia mostra msg
        print ("alunos não cadastrados")
        return
    else:
        alunos_order =alunos.copy()
        alunos_order.sort() #ordena valores no vetor 
        for i in range (len (alunos_order)):
            print(f"{i+1} - {alunos_order [i]}")

def editar():
    if len (alunos)==0:
        print ("alunos não cadastrados")
        return
    else:
        listar()
        indice = int(input("digite o numero do aluno:"))
        print(f"sua escolha foi {alunos[indice-1]}")
        confirma= int(input("deseja realmente atualizar o aluno ? \n1-sim \n2-não\ndigite aqui :"))
        if confirma == 1:
            aluno=input("digite o nome do aluno :")
            alunos[indice-1] = aluno.upper()
        else:
            print("atualização cancelada !")

def deletar():
        listar()
        indice = int(input("digite o numero do aluno:"))
        print(f"sua escolha foi {alunos[indice-1]}")
        confirma= int(input("deseja realmente atualizar o aluno ? \n1-sim \n2-não\ndigite aqui :"))
        if confirma == 1:
            alunos.remove(alunos [indice-1] )
        else:
            print("remover cancelada !")

    

    

while (True): # faz primeiro testa depois 
    print("Menu")
    print("1 - cadastrar")
    print("2 - editar")
    print("3 - deletar")
    print("4 - exibir")
    print("9 - sair")

    try: #tratamento de erro/exceção
        op_menu = int (input("Digite a opção desejada :"))
    except ValueError:
        print("erro: opção inválida")
        continue
    
    match op_menu:
        case 1:
            print("iniciar cadastro")
            cadastrar()
        case 2:
            print("editar")
            editar()
        case 3:
            print("deletar")
            deletar()
        case 4:
            print("exibir")
            op_lista = int(input("digite \n1 para listar \n2 para listar ordenado crescente\ndigite aqui: "))
            if op_lista == 1:
                listar()
            elif op_lista == 2:
                ordenar()
            else:
                print("opção invalida!")
        case 9:
            print("sair")

        case _:
            print("opção invalida!")
        
    

    if op_menu != 9 : # teste repetição while
        continue
    else:
        print("\nApp encerrado pelo usuário.\n")
        break



    