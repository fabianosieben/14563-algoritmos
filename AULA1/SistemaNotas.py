# Sistema de notas escolares com menu, cadastro , edição , deleção e listar.

print("-" * 34)
print("|---Sistema de Notas escolares---|")
print("-" * 34)

alunos=[]
alunos.append("fabiano")
alunos.append("caio")
alunos.append("joao")



def cadastrar():
    aluno = input(" digite o nome do aluno :")
    alunos.append(aluno.upper()) # upper letras maiusculas 

def listar ():
    if len (alunos)==0:
        print ("alunos não cadastrados")
        return
    else:
        for i in range (len (alunos)):
            print(f"{i+1} - {alunos [i]}")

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

    if op_menu > 4 and op_menu < 9 or op_menu > 9 or op_menu < 1 :
        print("erro: opção menu inválida")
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

    if op_menu != 9 : # teste repetição while
        continue
    else:
        print("\napp encerrada pelo usuário\n")
        break



    