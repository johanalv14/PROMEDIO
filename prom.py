num_estudiantes = int(input("¿Cuántos estudiantes hay? "))
num_materias = int(input("¿Cuántas materias tiene el grupo? "))

matriz = []
print("\n--- Captura de calificaciones (0–100) ---")

for i in range(num_estudiantes):
    fila = []
    print(f"\nEstudiante {i+1}:")
    for j in range(num_materias):
        calificacion = float(input(f"  Calificación en materia {j+1}: "))
        fila.append(calificacion)
    matriz.append(fila)

print("\n--- Matriz de calificaciones ---")
for fila in matriz:
    print("  ".join(f"{x:6.2f}" for x in fila))

print("\n--- Promedio por estudiante ---")
for i in range(num_estudiantes):
    promedio = sum(matriz[i]) / num_materias
    print(f"Estudiante {i+1}: {promedio:.2f}")

print("\n--- Promedio por materia ---")
for j in range(num_materias):
    suma = 0
    for i in range(num_estudiantes):
        suma += matriz[i][j]
    promedio = suma / num_estudiantes
    print(f"Materia {j+1}: {promedio:.2f}")

calificaciones_planas = [cal for fila in matriz for cal in fila]
maxima = max(calificaciones_planas)
minima = min(calificaciones_planas)

print(f"\nCalificación más alta: {maxima}")
print(f"Calificación más baja: {minima}")
