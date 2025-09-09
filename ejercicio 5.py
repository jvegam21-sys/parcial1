#
#Juan David vega Medina
#
# istema de gestión de estudiantes (mini-proyecto parcial). Cree un programa que:
# 1. Permita ingresar estudiantes con su nombre y nota (usando ciclo while, hasta que el usuario escriba "fin").
# 2. Guarde los datos en una lista de diccionarios. Ejemplo: [{"nombre": "Ana", "nota": 4.5}, {"nombre": "Luis", "nota": 3.2}]
# 3. Defina funciones para: 
#  promedio_notas(estudiantes) → retorna el promedio.
# mejor_estudiante(estudiantes) → retorna el nombre y nota del mejor.
# peor_estudiante(estudiantes) → retorna el nombre y nota del peor.
# 4. Imprima un reporte final: número de estudiantes, promedio, mejor y peor estudiante.



#  Calcula el promedio de todas las notas
def promedio_notas(estudiantes):
    if not estudiantes:
        return 0
    suma = sum(e["nota"] for e in estudiantes)
    return suma / len(estudiantes)

# Encuentra al estudiante con mejor nota
def mejor_estudiante(estudiantes):
    if not estudiantes:
        return None
    return max(estudiantes, key=lambda e: e["nota"])

# Encuentra al estudiante con peor nota
def peor_estudiante(estudiantes):
    if not estudiantes:
        return None
    return min(estudiantes, key=lambda e: e["nota"])

# --- Programa principal ---

estudiantes = []

print("Ingrese estudiantes y sus notas. Escriba 'fin' como nombre para terminar.")

while True:
    nombre = input("Nombre del estudiante: ").strip()
    if nombre.lower() == "fin":
        break
    try:
        nota = float(input("Nota del estudiante: "))
        if nota < 0 or nota > 5:
            print("La nota debe estar entre 0 y 5. Intente de nuevo.")
            continue
        estudiantes.append({"nombre": nombre, "nota": nota})
    except ValueError:
        print("Error: la nota debe ser un número. Intente de nuevo.")

# --- Reporte final ---

print("\n--- Reporte Final ---")

if estudiantes:
    print(f"Total de estudiantes: {len(estudiantes)}")
    print(f"Promedio de notas: {promedio_notas(estudiantes):.2f}")

    mejor = mejor_estudiante(estudiantes)
    peor = peor_estudiante(estudiantes)

    if mejor:
        print(f"Mejor estudiante: {mejor['nombre']} con nota {mejor['nota']}")
    if peor:
        print(f"Peor estudiante: {peor['nombre']} con nota {peor['nota']}")

    # Extra: ordenar estudiantes por nota (menor a mayor)
    print("\nEstudiantes ordenados por nota (menor a mayor):")
    for e in sorted(estudiantes, key=lambda x: x["nota"]):
        print(f"{e['nombre']}: {e['nota']}")
else:
    print("No se ingresaron estudiantes.")