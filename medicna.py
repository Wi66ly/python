def pedir_entero_positivo(mensaje):
    while True:
        try:
            valor = int(input(mensaje))
            if valor > 0:
                return valor
            print("Por favor, ingrese un número mayor a 0.")
        except ValueError:
            print("Entrada inválida. Ingrese solo números enteros.")

def pedir_precio(mensaje, por_defecto=500.0):
    while True:
        entrada = input(mensaje).strip()
        if not entrada:
            return por_defecto
        try:
            valor = float(entrada)
            if valor > 0:
                return valor
            print("El precio debe ser mayor a 0.")
        except ValueError:
            print("Entrada inválida. Ingrese un valor numérico válido.")

def calcular_total_mascarillas():
    NOMBRE_EMPRESA = "Siempre Limpio"
    COMUNA_ORIGEN = "Santiago"
    IVA = 0.19

    print(f"=== SISTEMA DE VENTAS - {NOMBRE_EMPRESA} ===")
    print(f"Punto de origen: {COMUNA_ORIGEN}\n")

    cantidad = pedir_entero_positivo("Ingrese la cantidad de mascarillas: ")
    precio_unitario = pedir_precio("Ingrese el precio unitario neto [ENTER para $500]: ")
    
    subtotal_neto = cantidad * precio_unitario

    # Selección numérica de comuna
    print("\n--- SELECCIÓN DE COMUNA DE DESTINO ---")
    print("1. Santiago (Misma comuna)")
    print("2. Comuna aledaña (Providencia, Ñuñoa, Estación Central, etc.)")
    print("3. Otra comuna / Regiones")
    
    opcion_comuna = ""
    while opcion_comuna not in ["1", "2", "3"]:
        opcion_comuna = input("Seleccione el número de la comuna de destino (1-3): ").strip()
        if opcion_comuna not in ["1", "2", "3"]:
            print("Opción inválida. Elija 1, 2 o 3.")

    # Mapeo de datos según el número elegido
    datos_comunas = {
        "1": {"nombre": "Santiago", "costo": 1000, "etiqueta": "Misma comuna"},
        "2": {"nombre": "Comuna Aledaña", "costo": 2000, "etiqueta": "Comuna aledaña"},
        "3": {"nombre": "Otra Comuna / Región", "costo": 3000, "etiqueta": "Otra comuna"}
    }

    comuna_destino = datos_comunas[opcion_comuna]["nombre"]

    # Determinar costo de envío según subtotal
    if subtotal_neto > 15000:
        costo_envio = 0
        tipo_envio_str = "Gratis (Compra > $15.000)"
    else:
        costo_envio = datos_comunas[opcion_comuna]["costo"]
        tipo_envio_str = datos_comunas[opcion_comuna]["etiqueta"]

    # Cálculos finales
    base_imponible = subtotal_neto + costo_envio
    monto_iva = base_imponible * IVA
    total_a_pagar = base_imponible + monto_iva

    # Comprobante
    print("\n" + "=" * 48)
    print("            COMPROBANTE DE COMPRA")
    print(f"          Empresa: {NOMBRE_EMPRESA}")
    print("=" * 48)
    print(f"Comuna de origen:        {COMUNA_ORIGEN}")
    print(f"Comuna de destino:       {comuna_destino}")
    print(f"Cantidad de mascarillas: {cantidad}")
    print(f"Precio unitario neto:    ${precio_unitario:,.0f}")
    print(f"Subtotal mascarillas:    ${subtotal_neto:,.0f}")
    print(f"Costo envío ({tipo_envio_str}): ${costo_envio:,.0f}")
    print("-" * 48)
    print(f"Monto Neto Total:        ${base_imponible:,.0f}")
    print(f"IVA (19%):               ${monto_iva:,.0f}")
    print("=" * 48)
    print(f"TOTAL A PAGAR:           ${total_a_pagar:,.0f}")
    print("=" * 48)

if __name__ == "__main__":
    calcular_total_mascarillas()