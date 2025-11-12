#punto 2.1
numero=int(input("Ingrese un número: "))
if numero % 2==0: 
    print("El número es par")
else: 
    print("El número es impar")

#punto 2.2

lista=[1,2,3,4,5]
for n in lista:
    print(f"El cuadrado de {n} es: {n**2}")

#punto 2.3

entrada=""
while entrada !=0: 
    entrada= int (input("Introduce un número (escribe 0 para salir): "))
    if entrada !=0:
        print(f"Has ingresado el número{entrada}")
    else: 
        print("Has solicitado salir del bucle")