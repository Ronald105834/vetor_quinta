import os 
os.system("cls")

# Criando um vetor

lista_numeros = [] 

# Ler numeros do usuario 
for i in range(6): 
    num = int(input(f"Digite o {i+1}º  
número: "))
    numeros.append(num)
 
# Contadores 
pares = 0 
impares = 0 

# Verifica cada número 
for n in numeros:
    if n % 2 == 0: 
        pares += 1                                              
    else: 
        impares += 1  
lista_numeros.append(numero)


# Mostra resultados 
print("\nNúmeros digitados:", numeros)
print("Quantidade de pares:", pares)
print("Quantidade de impares:", impares)


