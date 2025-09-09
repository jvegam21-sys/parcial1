#
# Juan David Vega Medina
#
#Cree un programa que pida al usuario un número entero positivo y:
# Imprima todos los números primos menores o iguales a ese número.
# Al final, indique cuántos primos se encontraron. (Debe usarse ciclo for o while, no librerías externas)

# Numero al usuario
n = int(input("Ingrese un número entero positivo: "))

#conteo de numeros primos encontrados 
contador_primos = 0

print(f"Numeros primos menores o iguales a {n}:")

for num in range(2, n + 1):
    es_primo = True

    #verificamos si el numero es divisible 
    for i in range(2, num):
        if num % i == 0:
            es_primo = False
            break
    # Si es primo, lo mostramos y sumamos al contador
    if es_primo:
        print(num, end=" ")
        contador_primos += 1

# mostramos el total de primos encontrados
print(f"\nCantidad de primos encontrados: {contador_primos}")
