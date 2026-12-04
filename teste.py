quant_linhas = 5
quant_colunas = 5

linha = 1
while linha <= quant_linhas:
    coluna = 1
    while coluna <= quant_colunas:
        print(f'({linha},{coluna})', end=' ')
        coluna += 1
    print()
    linha += 1