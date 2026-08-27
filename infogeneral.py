# Solicitar datos personales
nombre = input("Ingrese el nombre: ")
edad = int(input("Ingrese la edad: "))

# Validacion para asegurar que el celular sea solo numerico
while True:
    celular = input("Ingrese el numero de celular: ").strip()
    if celular.isdigit():
        break
    print("Error: Ingrese solo digitos numericos, no palabras ni letras.")

# Menu de opciones para el genero
print("\nSeleccione el genero:")
print("1. Varon")
print("2. Mujer")
print("3. Prefiero no responder")

while True:
    opcion = input("Ingrese una opcion (1, 2 o 3): ").strip()
    if opcion in ["1", "2", "3"]:
        break
    print("Error: Opcion no valida. Ingrese unicamente 1, 2 o 3.")

# Determinar el texto del genero segun la opcion
if opcion == "1":
    genero_texto = "Varon"
elif opcion == "2":
    genero_texto = "Mujer"
else:
    genero_texto = "Prefiero no responder"

# Mostrar el resumen total de lo ingresado y escogido
print("\n--- RESUMEN DE DATOS ---")
print(f"Nombre: {nombre}")
print(f"Edad: {edad} anos")
print(f"Numero de celular: {celular}")
print(f"Genero seleccionado: {genero_texto}")