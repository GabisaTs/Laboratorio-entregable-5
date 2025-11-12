def calculadora():
    num1=float(input("digite el primer valor: "))
    num2=float(input("digite el segundo valor: "))
    operacion=input("elige que operaciones realizarás (+,-,*,/)")
    if operacion =="+":
        print(f"resultado es {num1+num2}")
    elif operacion=="-":
        print(f"resultado es {num1-num2}")
    elif operacion=="*":
        print(f"resultado es {num1*num2}")
    elif operacion == "/":
        if num2!=0:
            print(f"resultado es {num1/num2}")
        else:
            print("No se puede dividir por 0")
    else:
        print("operacion invalida")
calculadora()  

import random
aleatorio=random.randint(1,100)
adivinanza=-1
while adivinanza!= aleatorio:
    adivinanza=int(input("Adivina un número entre 1 y 100: "))
    if adivinanza<aleatorio:
        print("El número a adivinar es mayor")
    elif adivinanza>aleatorio:
        print("El número a adivinar es menor")
    else:
        print("Adivinaste el número")