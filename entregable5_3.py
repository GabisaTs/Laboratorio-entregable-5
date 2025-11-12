estudiantes =["Juan","Ana","Luis"]
for n in estudiantes:
    print(f"Estudiante {n}")
#Diccionario simple
diccionario={
    "Juan":"juan@gmail.com",
    "Ana": "ana@gmail.com",
    "Luis":"Luis@gmail.com"
}
for clave, valor in diccionario.items():
    print(f"Nombre {clave}, correo{valor}")
#Script
nuevo_estudiante=input("Digita el nombre del estudiante: ")
estudiantes.append(nuevo_estudiante)
print("La lista actualizada de estudiantes es ", estudiantes)
nuevo_clave=input("digita el nombre del estudiante: ")
nuevo_valor=input("digite el correo del estudiante: ")
diccionario[nuevo_clave]=nuevo_valor
print(f"Diccionario actualizado", diccionario)