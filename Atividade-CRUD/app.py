contatos = []

opcao = 0

def cadastrar():
    contato = {
        "Nome": input('DIGITE O NOME DO CONTATO.\n> '),
        "Telefone": input('DIGITE O TELEFONE DO CONTATO.\n> '),
        "Email": input('DIGITE O E-MAIL DO CONTATO.\n> '),
    }

    contatos.append(contato)
    print(f'Contato "{contato["Nome"]}" cadastrado com sucesso!')

def listar():
    for i, contato in enumerate(contatos, 1):
        print(f'Contato {i}\n')
        print('\n'.join(f"{chave}: {valor}" for chave, valor in contato.items()))
        print('-' * 20,'\n')

def atualizar(nome):
    encontrado = False
    escolha = 0

    for contato in contatos:
        if contato["Nome"].lower() == nome.lower():

            while escolha != 4:
                print(f'O que deseja fazer?\n')
                print(f'1 - Atualizar nome.')
                print(f'2 - Atualizar Telefone.')
                print(f'3 - Atualizar E-mail.')
                print(f'4 - Sair\n')
                escolha = int(input('> '))
                if escolha == 1:
                    contato["Nome"] = str(input('\nDIGITE O NOVO NOME DO CONTATO.\n> '))
                elif escolha == 2:
                    contato["Telefone"] = str(input('\nDIGIGTE O NOVO TEELFONE DO CONTATO.\n> '))
                elif escolha == 3:
                    contato["Email"] = str(input('\nDIGITE O NOVO EMAIL DO CONTATO.\n> '))
                elif escolha > 4:
                    print(f'Escolha uma opção válida')

            encontrado = True
            break
    if not encontrado:
        print(f'Contato não encontrado')

def excluir(nome):
    encontrado = False

    for contato in contatos:
        if contato["Nome"].lower() == nome.lower():

            contatos.remove(contato)
            print(f'Contato Exlucído com sucesso!')
            encontrado = True
            break
    if not encontrado:
        print(f'Contato não encontrado')

print(f'Olá, bem vindo a sua lista de contatos.')

while opcao != 5:
    print(f'O que deseja fazer?\n')
    print(f'1 - Cadastrar um novo contato.')
    print(f'2 - Listar os seus contatos.')
    print(f'3 - Atualizar um contato.')
    print(f'4 - Excluir um contato.')
    print(f'5 - Sair\n')
    opcao = int(input('> '))

    if opcao == 1:
        cadastrar()
    elif opcao == 2:
        listar()
    elif opcao == 3:
        nome = str(input('QUAL É O NOME DO CONTATO QUE VOCE DESEJA ATUALIZAR?\n> '))
        atualizar(nome)
    elif opcao == 4:
        nome = str(input('QUAL É O NOME DO CONTATO QUE VOCE DESEJA EXCLUIR?\n> '))
        excluir(nome)
    elif opcao > 5:
        print(f'Escolha uma opção válida')
    
print(f'Encerrando o programa.')