def promedio_total(n1,n2,n3):
    suma = n1 + n2 + n3
    promedio = suma / 3
    return promedio
while True:
    print("Sistema de calificaciones")
    nombre = input("Nombre del estudiante: ")
    print("Ingrese las calificaciones")
    n1 = float(input("Calificación 1: "))
    n2 = float(input("Calificación 2: "))
    n3 = float(input("Calificacion 3: "))
    nfinal = promedio_total(n1, n2, n3)
    print(F"Nota final del estudiante {nombre} es: {nfinal} ")
    opcion = input("Volver a intentar (SI/NO): ")
    if opcion.upper() == "SI":
        pass
    else:
        print("Cerrar sistema")
        break

