# Lê a quantidade de respondentes
n = int(input("Digite a quantidade de respondentes: "))

soma_idades = 0

# Lê cada idade e soma
for i in range(n):
    idade = int(input(f"Digite a idade do respondente {i+1}: "))
    soma_idades += idade

# Calcula a média
media = soma_idades / n

print(f"A média de idade é: {media:.2f}")
