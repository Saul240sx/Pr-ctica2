from POO import Operaciones

Mis_operaciones = Operaciones()
opcion = None
salida = False

while not salida:
    print("¿Qué quieres hacer?")
    print("1. Suma de los primeros N números")
    print("2. Factorial de un número")
    print("3. Tabla de multiplicar")
    print("4. Cálculo de promedio de notas")
    print("5. Potencia de un número")
    print("6. Suma de números pares en un")
    opcion = input("Ingresa el número de la opción: ")

    if opcion == "1":
        Mis_operaciones.Suma_Primeros_Numeros()
    elif opcion == "2":
        Mis_operaciones.Factorial()
    elif opcion == "3":
        Mis_operaciones.Tabla_Multiplicar()
    elif opcion == "4":
        Mis_operaciones.CalculoNotas()
    elif opcion == "5":
        Mis_operaciones.Potencia()
    elif opcion == "6":
        Mis_operaciones.Suma_Pares_Rango()
    elif opcion == "7":
        salida = True
        print("¡Hasta luego!")
    else:
        print("Opción no válida, por favor ingresa un número del 1 al 7.")
        