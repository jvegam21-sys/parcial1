#
# Juan David Vega Medina
# 
# Defina una función con parámetros por omisión llamada calcular_descuento(precio, descuento=10) que:
# Reciba el precio de un producto y un descuento (por defecto 10%).
# Retorne el precio final después del descuento.
# El programa debe pedir al usuario al menos 3 precios de productos y mostrar el valor total a pagar.

# Definimos una funcion que calcula el precio final de un producto
def calcular_descuento(precio, descuento=10):

    # sacamos el porcentaje que se descuenta
    rebaja = precio * (descuento / 100)

    # precio final que sera el original menos esa rebaja

    precio_final = precio - rebaja
    return precio_final

# Ahora pedimos al usuario que ingrese al menos 3 precios

# Usamos una lista para guardarlos y poder sumarlos al final

precios_finales = []

print("Ingrese al menos 3 precios de productos (uno por uno):")

# Hacemos un ciclo para pedir los 3 precios
for i in range(3):
    precio = float(input(f"Ingrese el precio del producto {i+1}: "))

    # usamos la función para aplicar el descuento
    precio_con_descuento = calcular_descuento(precio)
    precios_finales.append(precio_con_descuento)



# Calculamos el valor total sumando todos los precios con descuento
total = sum(precios_finales)

# Mostramos el resultado final
print("\n--- Factura final ---")
for idx, p in enumerate(precios_finales, start=1):
    print(f"Producto {idx}: {p:.2f}")

print(f"\nValor total a pagar: {total:.2f}")
