def pedir_numero_entero(mensaje):
    while True:
        entrada = input(mensaje).strip()
        
        # Rechazar si contiene coma o punto
        if "," in entrada or "." in entrada:
            print("     [!] Error: No se aceptan comas ni decimales. Ingrese enteros.")
            continue
            
        # Validar si es un numero entero (permite positivos y negativos)
        if entrada.lstrip('-').isdigit() and entrada != "-":
            return int(entrada)
        else:
            print("     [!] Error: Ingrese un numero entero valido (sin letras ni simbolos).")

# Encabezado decorativo
print("=" * 45)
print("       COMPARADOR DE NUMEROS ENTEROS         ")
print("=" * 45)

# Captura de datos ordenada con validacion
print("\n [?] Ingrese tres numeros enteros sin comas:\n")
num1 = pedir_numero_entero("     Primer numero  : ")
num2 = pedir_numero_entero("     Segundo numero : ")
num3 = pedir_numero_entero("     Tercer numero  : ")

# Logica para determinar el mayor
mayor = max(num1, num2, num3)

# Cuadro visual de resultados
print("\n" + "-" * 45)
print(" |               RESULTADO FINAL             |")
print(" " + "-" * 45)
print(f" |  Valores ingresados:  [ {num1} ]  [ {num2} ]  [ {num3} ]")
print(f" |  El numero mayor es:  >>>  {mayor}  <<<")
print(" " + "-" * 45)