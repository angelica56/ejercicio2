# Crear un diccionario donde cada asignatura tenga un conjunto de alumnos que asistieron
# Calcular cuántos días distintos asistió cada alumno
# Identificar al alumno con mayor número de asistencias totales

asistencias = [
    ("Matemáticas", "Juan", "2024-09-01"),
    ("Matemáticas", "Ana", "2024-09-01"),
    ("Física", "Juan", "2024-09-01"),
    ("Matemáticas", "Juan", "2024-09-02"),
    ("Física", "Ana", "2024-09-02")
]

asignaturas = {}
dias_por_alumno = {}
total_asistencias = {}


for asignatura, alumno, fecha in asistencias:


    if asignatura not in asignaturas:
        asignaturas[asignatura] = set()
    asignaturas[asignatura].add(alumno)

 
    if alumno not in dias_por_alumno:
        dias_por_alumno[alumno] = set()
    dias_por_alumno[alumno].add(fecha)

 
    total_asistencias[alumno] = total_asistencias.get(alumno, 0) + 1


mejor_alumno = max(total_asistencias, key=total_asistencias.get)


print(f"RESULTADOS ")

print(f"Asignaturas y alumnos:")
for materia, alumnos in asignaturas.items():
    print(materia, ":", alumnos)

print(f"Días distintos por alumno:")
for alumno, dias in dias_por_alumno.items():
    print(alumno, "=", len(dias), "días")

print(f"Alumno con más asistencias:")
print(mejor_alumno)
