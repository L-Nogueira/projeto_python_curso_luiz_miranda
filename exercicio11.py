import subprocess

lista_de_compras = []
add_outro = ''
remover_outro = ''

while True:
    subprocess.run('clear')
    
    try:

        if add_outro or remover_outro:
            pass
        else:
            opcoes_menu = (1, 2, 3, 4)
            print('Escolha uma das opções no menu abaixo')
            print('1 - Adicionar ítem à lista\n2 - Remover ítem da lista\n3 - Conferir a lista\n4 - Encerrar o programa')
            opcao = int(input('Digite o que deseja: '))
        
        if opcao not in opcoes_menu:
            print('Opção inválida, escolha uma opção entre 1 e 4.')
            continue
        else:
            if opcao == 1 or add_outro == 's':
                subprocess.run('clear')
                add_outro = ''
                lista_de_compras.append(input('Digite o ítem que deseja adicionar: '))
                mais_um_item = input('Deseja adicionar mais um ítem? (S/N): ')
                if mais_um_item.lower() == 's':
                    add_outro = 's'
                else:
                    continue

            if opcao == 2 or remover_outro == 's':
                subprocess.run('clear')
                remover_outro = ''
                print('A sua alista atualmente possui os seguintes ítens:')
                print(f'{' LISTA DE COMPRAS ':=^100}')
                for index, item in enumerate(lista_de_compras):
                    print(f'{index + 1} - {item}')
                print('='*100)
                try:
                    remover = int(input('Digite o número do ítem que deseja remover ou aperte qualquer tecla para voltar ao menu: '))
                    if (remover - 1) <= len(lista_de_compras):
                        removido = lista_de_compras.pop(remover - 1)
                        print(f'O item "{removido}", foi removido da sua lista de compras.')
                        mais_um_item = input('Deseja remover mais um ítem? (S/N): ')
                        if mais_um_item.lower() == 's':
                            remover_outro = 's'
                        else:
                            continue
                except:
                    continue

            if opcao == 3:
                subprocess.run('clear')
                print(f'{' LISTA DE COMPRAS ':=^100}')
                for index, item in enumerate(lista_de_compras):
                    print(f'{index + 1} - {item}')
                print('='*100)
                sair = int(input('Digite 1 para voltar ao menu ou 0 para sair do programa: '))
                if sair == 1:
                    continue
                else:
                    break

            if opcao == 4:
                subprocess.run('clear')
                print('Saindo do programa.')
                input('Aperte enter para encerrar.')
                break

    except:
        print('Digite somente números entre 1 e 4.')
        continue

