# Solicitar el número al usuario
num = int(input("Ingrese un número positivo: "))

# Validar que el número sea positivo
if num > 0:
    print(f"\nTabla de multiplicar del {num}:")
    for i in range(1, 11):
        print(f"{num} x {i} = {num * i}")
else:
    print("Error: El número ingresado debe ser positivo (mayor a 0).")