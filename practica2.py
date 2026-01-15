import os

def suma(a, b):
    return a+b

def resta(a, b):
    return a-b

def multiplicacion(a, b):
    return a*b

def division(a, b):
    return a/b

def salir():
    exit()

while True:

    opcion = input("Eliga una opción\n 1. Suma\n 2. Resta\n 3. Multiplicación\n 4. División\n 5. Salir\n")
    
    if opcion == "5":
        salir()

    num1 = int(input("Ingresa el primer numero: "))
    num2 = int(input("Ingresa el segundo numero: "))

    if(opcion == "1"): 
        print("El resultado de la suma de", num1, "+", num2, "=", suma(num1, num2), "\n")
    if(opcion == "2"):
        print("El resultado de la resta de", num1, "-", num2, "=", resta(num1, num2), "\n")
    if(opcion == "3"):
        print("El resultado de la multiplicación de", num1, "*", num2, "=", multiplicacion(num1, num2), "\n")
    if(opcion == "4"):
        print("El resultado de la división de", num1, "/", num2, "=", division(num1, num2), "\n")