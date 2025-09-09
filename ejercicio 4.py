#
#Juan David vega Medina
#
# Implemente un programa que use try–except para:
# Pedir al usuario dos números enteros.
# Calcular la división entre ellos.
# Si el usuario ingresa un valor no numérico → mostrar "Error: Debe ingresar números enteros".
# Si intenta dividir entre cero → mostrar "Error: No se puede dividir entre cero".

# Vamos a pedir dos números y dividirlos.

try:
    # Pedimos el primer número

    num1 = int(input("Ingrese el primer número entero: ")
    )

    # Pedimos el segundo número

    num2 = int(input("Ingrese el segundo número entero: "))

    # Intentamos hacer la división
    
    resultado = num1 / num2
    print(f"El resultado de {num1} ÷ {num2} es: {resultado}")

# Si el usuario no escribe un número entero, cae aquí
except ValueError:
    print("Error: Debe ingresar números enteros")

# Si intenta dividir por cero, cae aquí
except ZeroDivisionError:
    print("Error: No se puede dividir entre cero")

# Si ocurre cualquier otra cosa rara, cae aquí
except Exception as e:
    print(f"Ocurrió un error inesperado: {e}")
