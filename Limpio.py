# ============================================================
# EMPRESA: Limpio
# SISTEMA DE VENTAS Y FACTURACIÓN SANITARIA
# ============================================================

def sistema_ventas_limpio():
    NOMBRE_EMPRESA = "Limpio"
    CODIGO_DESCUENTO = "HIGIENE"  # Código de descuento solicitado
    PORCENTAJE_DESCUENTO = 0.10   # 10% de descuento (X%)
    IVA_PORCENTAJE = 0.19

    # Listado de precios netos por artículo
    PRECIOS_ARTICULOS = {
        "Mascarillas clínicas": 1000,
        "Guantes clínicos": 1000,
        "Delantal clínico": 2000,
        "Amonio Cuaternario": 3000
    }

    print("=" * 60)
    print(f"     BIENVENIDO A LIMPIEZA SANITARIA '{NOMBRE_EMPRESA.upper()}'")
    print("=" * 60)
    print("LISTADO DE PRECIOS POR ARTÍCULO (VALORES NETOS):")
    print(f"{'Artículo':<22} {'Precio Neto':<12} {'IVA (19%)':<12} {'Precio Final':<12}")
    print("-" * 60)
    for prod, precio in PRECIOS_ARTICULOS.items():
        iva = precio * IVA_PORCENTAJE
        p_final = precio + iva
        print(f"{prod:<22} ${precio:<11,.0f} ${iva:<11,.0f} ${p_final:<11,.0f}")
    print("=" * 60 + "\n")

    # Ingreso de cantidad por cada producto
    cantidades = {}
    total_unidades = 0

    print("--- INGRESO DE PRODUCTOS ---")
    for producto in PRECIOS_ARTICULOS.keys():
        while True:
            try:
                cant = int(input(f"Ingrese la cantidad de {producto}: "))
                if cant < 0:
                    print("  [!] La cantidad no puede ser negativa.")
                    continue
                cantidades[producto] = cant
                total_unidades += cant
                break
            except ValueError:
                print("  [!] Ingrese un número entero válido.")

    if total_unidades == 0:
        print("\n[!] No ha seleccionado ningún artículo. Total a pagar: $0")
        return

    # Subtotal Neto
    subtotal_neto = sum(cantidades[p] * PRECIOS_ARTICULOS[p] for p in PRECIOS_ARTICULOS)

    # Consulta de código de descuento
    print("\n--- CÓDIGO DE DESCUENTO ---")
    tiene_codigo = input("¿Posee código de descuento? (s/n): ").strip().lower()
    
    monto_descuento = 0.0
    aplica_descuento = False

    if tiene_codigo in ["s", "si", "sí"]:
        codigo_ingresado = input("Ingrese el código de descuento: ").strip().upper()
        if codigo_ingresado == CODIGO_DESCUENTO:
            aplica_descuento = True
            monto_descuento = subtotal_neto * PORCENTAJE_DESCUENTO
            print(f" -> ¡Código '{CODIGO_DESCUENTO}' aceptado! Se aplicó un {int(PORCENTAJE_DESCUENTO * 100)}% de descuento (-${monto_descuento:,.0f}).")
        else:
            print(f" -> Código '{codigo_ingresado}' no válido. Se procede sin descuento.")
    else:
        print(" -> No se aplicó descuento.")

    # Cálculos finales
    neto_con_descuento = subtotal_neto - monto_descuento
    monto_iva = neto_con_descuento * IVA_PORCENTAJE
    total_a_pagar = neto_con_descuento + monto_iva

    # Emisión de Comprobante / Boleta
    print("\n" + "=" * 60)
    print(f"               BOLETA DE COMPRA")
    print(f"           Empresa: {NOMBRE_EMPRESA}")
    print("=" * 60)
    print(f"{'Artículo':<22} {'Cant.':<7} {'P. Neto U.':<12} {'Total Neto':<10}")
    print("-" * 60)

    for prod, cant in cantidades.items():
        if cant > 0:
            p_unit = PRECIOS_ARTICULOS[prod]
            t_prod = cant * p_unit
            print(f"{prod:<22} {cant:<7} ${p_unit:<11,.0f} ${t_prod:<9,.0f}")

    print("-" * 60)
    print(f"Subtotal Neto:                   ${subtotal_neto:>10,.0f}")
    if aplica_descuento:
        print(f"Descuento ({CODIGO_DESCUENTO}):            -${monto_descuento:>10,.0f}")
        print(f"Neto con Descuento:              ${neto_con_descuento:>10,.0f}")
    print(f"IVA (19%):                       ${monto_iva:>10,.0f}")
    print("=" * 60)
    print(f"TOTAL A PAGAR:                   ${total_a_pagar:>10,.0f}")
    print("=" * 60)

if __name__ == "__main__":
    sistema_ventas_limpio()