print("==============================================")
print("                   MI CALCULADORA")
print("==============================================")

while True:
    print("")
    print("¿Que opericiones deseas realizar?")
    print("1. sumar")      
    print("2. resta")
    print("3. potencia")
    print("4. division")
    print("5. multiplicacion")
    print("6. raiz cuadrada")
    print("7. fraccion")
    print("8. radiacion")
    print("9. SALIR")
    print("-----------------------------------")

    opcion = input("Elige una opcion: ")

    if opcion == "1":
        num1 = input("Ingresa el primer numero: ")
        num1 = int("num1")
        num2 = input("Ingresa el segundo numero: ")
        num2 = int("num2")
        print("El rusultado de la suma es:",num1 + num2)
  
    elif opcion == "2":
            num1 = input("Ingresa el primer numero: ")
            num1 = int("num1")
            num2 = input("Ingresa el segundo numero: ")
            num2 = int("num2")
            print("El rusultado de la suma es:",num1-num2)

    elif opcion == "3":
            num1 = input("Ingresa el primer numero: ")
            num1 = int("num1")
            num2 = input("Ingresa el segundo numero: ")
            num2 = int("num2")
            print("El rusultado de la suma es:",num1**num2)

    elif opcion == "4":
            num1 = input("Ingresa el primer numero : ")
            num1 = int("num1")
            num2 = input("Ingresa el segundo numero : ")
            num2 = int("num2")
            print("El resultado de la potencia es:", num1 / num2)

    elif opcion == "2":
            num1 = input("Ingresa el primer numero: ")
            num1 = int("num1")
            num2 = input("Ingresa el segundo numero: ")
            num2 = int("num2")
            print("El rusultado de la suma es:",num1*num2)

    elif opcion == "2":
            num1 = input("Ingresa el primer numero: ")
            num1 = int("num1")
            num2 = input("Ingresa el segundo numero: ")
            num2 = int("num2")
            print("El rusultado de la suma es:",num1-num2)