cpf = input("Digite o seu CPF: ")
cpf_sem_dig = str(cpf[0:11])
cpf_limpo = cpf_sem_dig.replace(".", "")

multiplicadores = [10, 9, 8, 7, 6, 5, 4, 3, 2]
multi_indice = 0
soma = 0

for letra in cpf_limpo:
    numero = int(letra)
    multiplicado = numero * multiplicadores[multi_indice]
    soma += multiplicado
    multi_indice += 1

soma_vezes_dez = soma * 10

modulo = soma_vezes_dez % 11



print(0 if modulo >= 9 else modulo)