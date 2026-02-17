class Operaciones:

    # Ejercicio 1: Suma de los primeros N números
    def Suma_Primeros_Numeros(self):
        N = int(input("Ingrese un número N: "))
        suma = 0
        for i in range(1, N + 1):
            suma += i
        print("La suma de los primeros", N, "números naturales es:", suma)

    # Ejercicio 2: Factorial de un número
    def Factorial(self):
        numero = int(input("Ingrese un número entero positivo: "))
        factorial = 1
        for i in range(1, numero + 1):
            factorial *= i
        print("El factorial de", numero, "es:", factorial)

    # Ejercicio 3: Tabla de multiplicar
    def Tabla_Multiplicar(self):
        numero = int(input("Ingrese un número para ver su tabla de multiplicar: "))
        for i in range(1, 11):
            resultado = numero * i
            print(numero, "x", i, "=", resultado)

    # Ejercicio 4: Cálculo de promedio de notas
    def CalculoNotas(self):
        suma = 0
        contador = 0

        print("Ingrese las notas (ingrese un número negativo para terminar):")
        while True:
            nota = float(input("Nota: "))
            if nota < 0:
                break
            suma += nota
            contador += 1

        if contador > 0:
            promedio = suma / contador
            print("El promedio de las notas es:", promedio)
        else:
            print("No se ingresaron notas válidas.")

    # Ejercicio 5:
    def Potencia(self):
        base =int(input("Ingrese la base:"))
        exponente = int(input("Ingrese el exponente:"))
        resultado = 1

        for i in range(exponente):
            resultado*=base
        print(base, "elevado a", exponente, "es", resultado)
    # Ejercicio 6:suma de números pares en un rango
    def Suma_Pares_Rango(self):
        A = int(input("Ingrese ele valor inicial (A):"))
        B = int(input("Ingrese el valor final (B):"))
        suma = 0

        for i in range(A, B + 1):
            if i % 2 == 0: 
                suma += i
        print("LA suma de los números pares entre", A, "y", B, "es:", suma)
