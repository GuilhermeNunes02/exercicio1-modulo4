# Lê a quantidade de experimentos
n = int(input())

# Contadores
total = 0
coelhos = 0
ratos = 0
sapos = 0

# Loop para ler todos os experimentos
for _ in range(n):
    entrada = input().split()
    quantidade = int(entrada[0])
    tipo = entrada[1].upper()

    total += quantidade

    if tipo == 'C':
        coelhos += quantidade
    elif tipo == 'R':
        ratos += quantidade
    elif tipo == 'S':
        sapos += quantidade

# Calcula percentuais
perc_coelhos = (coelhos / total) * 100
perc_ratos = (ratos / total) * 100
perc_sapos = (sapos / total) * 100

# Exibe resultados
print(f"Total: {total} cobaias")
print(f"Total de coelhos: {coelhos}")
print(f"Total de ratos: {ratos}")
print(f"Total de sapos: {sapos}")
print(f"Percentual de coelhos: {perc_coelhos:.2f} %")
print(f"Percentual de ratos: {perc_ratos:.2f} %")
print(f"Percentual de sapos: {perc_sapos:.2f} %")
