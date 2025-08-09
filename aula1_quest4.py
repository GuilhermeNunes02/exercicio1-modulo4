# Leitura da quantidade de valores
n = int(input("Digite quantos valores deseja informar: "))

maior = 0  # Inicialmente o maior é 0

# Enquanto ainda houver valores para ler
while n > 0:
    x = int(input("Digite um valor: "))
    
    if x > maior:
        maior = x
    
    n = n - 1

print("O maior valor digitado foi:", maior)
