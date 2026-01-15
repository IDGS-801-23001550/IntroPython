lista_de_numeros = []
numeros_pares = []
numeros_impares = []

parImpar = 0

for i in range (20):
    numero = int(input("Ingresa un numero: "))
    lista_de_numeros.append(numero)

    parImpar = numero % 2

    if parImpar == 0:
        numeros_pares.append(numero)
    else:
        numeros_impares.append(numero)

lista_de_numeros.sort()

print("\nLista de numeros:\n", lista_de_numeros)

for i in range(len(lista_de_numeros)):
    
    numero_actual = lista_de_numeros[i]
    
    if i == 0 or numero_actual != lista_de_numeros[i-1]:
        numRepetido = lista_de_numeros.count(numero_actual)

        if numRepetido > 1:
            print("El numero", numero_actual, "se repite", numRepetido, "veces")

print("\nNumeros pares:\n", numeros_pares)
print("\nNumeros impares:\n", numeros_impares)
