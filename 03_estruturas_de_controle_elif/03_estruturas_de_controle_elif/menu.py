# criar menu de sistema que só encerra app quando o usúario escolher 

print("-" * 23)
print("|---menu de sistema---|")
print("-" * 23)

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
        case 2:
            print("editar")
        case 3:
            print("deletar")
        case 4:
            print("exibir")
        case 9:
            print("sair")

    if op_menu != 9 : # teste repetição while
        continue
    else:
        print("\napp encerrada pelo usuário\n")
        break
