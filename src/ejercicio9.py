def limpiar_alumnos(students):
    alumnos = {}

    for s in students:
        name = s["name"]
        grade = s["grade"]
        status = s["status"]

        # Validar nombre
        if not name or name.strip() == "":
            continue

        # Validar nota
        if not grade or not str(grade).isdigit():
            continue

        # Normalizar
        name = name.strip().title()
        grade = int(grade)
        status = status.strip().title()

        # Evitar duplicados (quedarse con la mejor nota)
        if name not in alumnos or grade > alumnos[name]["grade"]:
            alumnos[name] = {
                "grade": grade,
                "status": status
            }

    # Ordenar
    return sorted(alumnos.items())