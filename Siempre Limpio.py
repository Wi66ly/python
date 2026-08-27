# Empresa: Siempre Limpio

def calcular_total_mascarillas():
    NOMBRE_EMPRESA = "Siempre Limpio"
    COMUNA_ORIGEN = "Santiago"  # Comuna base de la empresa
    IVA = 0.19
    
    print(f"=== SISTEMA DE VENTAS - {NOMBRE_EMPRESA} ===")
    print(f"Punto de origen: {COMUNA_ORIGEN}\n")
    
    # Entrada de datos
    cantidad = int(input("Ingrese la cantidad de mascarillas (X): "))
    comuna_destino = input("Ingrese el nombre de la comuna de destino: ").strip()
    
    precio_input = input("Ingrese el precio unitario neto [Presione ENTER para $500]: ")
    precio_unitario = float(precio_input) if precio_input.strip() else 500.0
    
    subtotal_neto = cantidad * precio_unitario
    
    # Determinar costo de envío
    if subtotal_neto > 15000:
        costo_envio = 0
        tipo_envio_str = "Gratis (Compra superior a $15.000)"
    else:
        print(f"\nTipo de zona para la comuna '{comuna_destino}':")
        print(f"1. Misma comuna ({COMUNA_ORIGEN}) - $1.000")
        print(f"2. Comuna aledaña a {COMUNA_ORIGEN} - $2.000")
        print("3. Otra comuna / Regiones - $3.000")
        opcion = input("Seleccione una opción (1-3): ")
        
        if opcion == "1":
            costo_envio = 1000
            tipo_envio_str = "Misma comuna"
        elif opcion == "2":
            costo_envio = 2000
            tipo_envio_str = "Comuna aledaña"
        else:
            costo_envio = 3000
            tipo_envio_str = "Otra comuna"

    # Cálculos
    base_imponible = subtotal_neto + costo_envio
    monto_iva = base_imponible * IVA
    total_a_pagar = base_imponible + monto_iva

    # Desglose final
    print("\n" + "=" * 48)
    print(f"           COMPROBANTE DE COMPRA")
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