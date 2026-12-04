import colorama, time, json
colorama.init(autoreset=True)
usuarios = []


def cadastrar_usuario():
    
    while True:

        nome = input("Digite o nome do usuário:").strip()

        if len(nome) <3:
            print(colorama.Fore.RED + "Seu nome precisa ter no mínimo 3 caracteres")
            continue


        for usuario in usuarios:
            if nome.lower() == usuario['nome'].lower().strip():
                print(colorama.Fore.RED + "Usuário já cadastrado")
                
                return 
        break


    while True: 
            try:
                idade = int(input("Digite a idade do usuário:"))
                if 0 < idade < 110:
                    break
                else:
                    print(colorama.Fore.RED + "Idade inválida")
                    return
            except ValueError:
                print(colorama.Fore.RED + "Por favor, insira um número.")
                continue

    while True:
            senha = input("Digite a senha do usuário:").strip()
            if len(senha) < 6:
                print(colorama.Fore.RED + "A sua senha precisa conter 6 caracteres ou mais")
                continue
            break
                    

    usuario = {
        "nome": nome,
        "idade": idade,
        "senha": senha
    }
    usuarios.append(usuario)

    
def procurar_usuario():
    usuario_procurado = input("Digite o nome do usuário: ").strip()

    for usuario in usuarios:
        if usuario_procurado.lower() == usuario["nome"].lower().strip():
            print(colorama.Fore.YELLOW + f'Usuário encontrado: {usuario["nome"]}\n Possui {usuario["idade"]} anos' )
            return

    print(colorama.Fore.RED + "Usuário não encontrado")

def apagar_usuario ():
    for usuarios_existentes in usuarios:
        print(f"Nome: {usuarios_existentes['nome']}")
    apagar = input("Digite qual usuário deseja apagar: ").strip()
    for apagamento in usuarios:
        if apagar.lower() == apagamento['nome'].lower():
            usuarios.remove(apagamento)
            print(colorama.Fore.GREEN + f"Usuario {apagamento['nome']} apagado com sucesso!")
            return
    else:
        print(colorama.Fore.RED + "Usuário não encontrado")
        return

    
def listar_usuarios():
    for mostrar_usuarios in usuarios:
        print(f"Nome: {mostrar_usuarios['nome']}, {mostrar_usuarios['idade']} anos.")  
    if not usuarios:
        print(colorama.Fore.RED + "Nenhum usuário cadastrado.")      

def mudar_senha():
    usuario_senha = input("Digite o nome do usuário para mudar a senha:").strip()
    for usuario_senham in usuarios:
        if usuario_senha.lower() == usuario_senham['nome'].lower():
            nova_senha = input("Digite a nova senha:").strip()
            if len(nova_senha) < 6:
                print("Sua senha é muito curta! deve ter 6 caracteres.")
            else:
                usuario_senham["senha"] = nova_senha
                print(colorama.Fore.YELLOW + f"Senha do usuário {usuario_senham['nome']}")
                print(colorama.Fore.GREEN + 'Senha alterada com sucesso!')
            continue
        break

    print("Usuário não encontrado")
    
def salvar_usuarios():
    with open("save.json", "w") as arquivo:
        json.dump(usuarios, arquivo, indent=4)
        print(colorama.Fore.GREEN + "Usuários salvos com sucesso!")

def carregar_usuarios():
    contas_salvas = 0
    try:
        with open("save.json", "r") as arquivo:
            usuarios_salvos = json.load(arquivo)

            for usuario_salvo in usuarios_salvos:
                usuario_existe = False

                for usuario_atual in usuarios:
                    if usuario_salvo['nome'].lower().strip() == usuario_atual['nome'].lower().strip():
                        usuario_existe = True
                        
                        break

                if not usuario_existe:
                    usuarios.append(usuario_salvo)
                    contas_salvas += 1

            print(colorama.Fore.GREEN + "Usuários carregados com sucesso!")

    except FileNotFoundError:
        print(colorama.Fore.RED + "Nenhum arquivo de usuários encontrado.")

    except json.JSONDecodeError:
        print(colorama.fore.red + "O arquivo JSON está corrompido!")

    print(colorama.Fore.GREEN + f"Foram Carregadas  {contas_salvas}  contas!")    

while True:

    print("Sistema de Usuários\n 1-Cadastrar Usuário\n 2-Procurar Usuário\n 3-Apagar Usuário\n 4-Listar Usuários\n 5-Mudar Senha\n 6-Salvar Usuários\n 7-Carregar Usuários\n 8-Sair\n")
   
    opcao = input("Selecione uma opção:").strip()
    match opcao:
        case "1":
          print("Iniciando cadastro...")
          cadastrar_usuario()

        case "2":
          print("Iniciando busca...")
          procurar_usuario()

        case "3":
            print("Acessando apagar usuário")
            apagar_usuario()
        case "4":
            print("Acessando lista...")
            time.sleep(0.3)
            listar_usuarios()

        case "5":
            print("Acessando mudança de senha...")
            mudar_senha()    
        case "8":
            print("saindo do sistema...")  
            break  
        case "6":
            print("Salvando usuários...")
            salvar_usuarios()
        case "7":
            print("Carregando usuários...")
            carregar_usuarios()
        case _:
            print(colorama.Fore.RED + "Insira uma das opções acima!")

            
