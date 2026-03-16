tareas = []

while True:
    print("\n--- Lista de Tareas ---")
    print("1. Agregar tarea")
    print("2. Ver tareas")
    print("3. Eliminar tarea")
    print("4. Salir")

    opcion = input("Opción: ")

    if opcion == "1":
        tarea = input("Nueva tarea: ")
        tareas.append(tarea)
        print("✅ Agregada")

    elif opcion == "2":
        print("\nMis Tareas:")
        for i, t in enumerate(tareas, 1):
            print(f"{i}. {t}")

    elif opcion == "3":
        idx = int(input("# a eliminar: "))
        # Se resta 1 porque las listas en Python empiezan en 0
        tareas.pop(idx - 1)
        print("🗑️ Tarea eliminada")

    elif opcion == "4":
        print("Saliendo del programa...")
        break