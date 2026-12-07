import subprocess
import time

lista_de_compras = []

while True:
    subprocess.run('clear')
    
    try:
        opcoes_menu = (1, 2, 3, 4)
        print('Escolha uma das opções no menu abaixo')
        print('1 - Adicionar ítem à lista\n2 - Remover ítem da lista\n3 - Conferir a lista\n4 - Encerrar o programa')
        opcao = int(input('Digite o que deseja: '))
        
        if opcao not in opcoes_menu:
            print('\nOpção inválida, escolha uma opção entre 1 e 4.')
            time.sleep(2)
            continue
        else:
            if opcao == 1:
                while True:
                    subprocess.run('clear')
                    produto = input('Digite o ítem que deseja adicionar: ')
                    if produto:
                        lista_de_compras.append(produto)
                    else:
                        print('Digite pelo menos um ítem.')
                    mais_um_item = input('Deseja adicionar mais um ítem? (S/N): ')
                    if mais_um_item.lower() == 's':
                        pass
                    elif mais_um_item.lower() == 'n':
                        print('\nRetornando ao menu principal...')
                        time.sleep(1)
                        break
                    else:
                        print('Opção inválida, digite S ou N.')
                        time.sleep(1)

            if opcao == 2:
                while True:
                    subprocess.run('clear')
                    print('A sua lista atualmente possui os seguintes ítens:')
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
                                pass
                            elif mais_um_item.lower() == 'n':
                                print('\nRetornando ao menu principal...')
                                time.sleep(1)
                                break
                            else:
                                print('Opção inválida, digite S ou N.')
                                time.sleep(1)
                        else:
                            print(f'Não há nenhum ítem listado com o ID: {remover}.')
                            input('Aperte enter para retornar ao menu.')
                            continue
                    except:
                        print('\nValor inválido. Retornando ao menu principal...')
                        time.sleep(1)
                        break

            if opcao == 3:
                subprocess.run('clear')
                if not lista_de_compras:
                    print(f'{' LISTA DE COMPRAS ':=^100}')
                    print('\n')
                    print(f'{' Sua lista está vazia ': ^100}')
                    print('\n')
                    print('='*100)
                    sair = int(input('Digite 1 para voltar ao menu ou 0 para sair do programa: '))
                else:
                    print(f'{' LISTA DE COMPRAS ':=^100}')
                    for index, item in enumerate(lista_de_compras):
                        print(f'{index + 1} - {item}')
                    print('='*100)
                    sair = int(input('Digite 1 para voltar ao menu ou 0 para sair do programa: '))
                if sair == 1:
                    print('\nRetornando ao menu principal...')
                    time.sleep(1)
                    continue
                else:
                    print('Saindo do programa...')
                    time.sleep(1)
                    break

            if opcao == 4:
                subprocess.run('clear')
                print('Saindo do programa...')
                time.sleep(1)
                break

    except:
        print('\nDigite somente números entre 1 e 4.')
        time.sleep(2)
        continue

