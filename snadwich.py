# ============================================================
# EMPRESA: Sanguchería "Siempre Limpio"
# SISTEMA DE VENTAS Y DELIVERY DE SÁNDWICHES
# ============================================================

def sistema_delivery():
    NOMBRE_EMPRESA = "Siempre Limpio"
    IVA_PORCENTAJE = 0.19
    DESCUENTO_PORCENTAJE = 0.10
    CODIGO_DESCUENTO = "R1co"

    # Listado de precios netos por artículo
    PRECIOS = {
        "Completo": 1000,
        "Churrasco": 1500,
        "Vegetariano": 2000,
        "Barros Luco": 3000
    }

    print("=" * 55)
    print(f"       BIENVENIDO A SANGUCHERÍA '{NOMBRE_EMPRESA.upper()}'")
    print("=" * 55)
    print("LISTADO DE PRECIOS POR ARTÍCULO (VALORES NETOS):")
    print(f"{'Artículo':<15} {'Precio Neto':<12} {'IVA (19%)':<12} {'Precio Final':<12}")
    print("-" * 55)
    for prod, precio in PRECIOS.items():
        iva = precio * IVA_PORCENTAJE
        p_final = precio + iva
        print(f"{prod:<15} ${precio:<11,.0f} ${iva:<11,.0f} ${p_final:<11,.0f}")
    print("=" * 55 + "\n")

    # Ingreso de cantidad por cada producto
    cantidades = {}
    total_unidades = 0

    print("--- INGRESO DE PEDIDO ---")
    for producto in PRECIOS.keys():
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
    subtotal_neto = sum(cantidades[p] * PRECIOS[p] for p in PRECIOS)

    # Consulta de código de descuento
    print("\n--- CÓDIGO DE DESCUENTO ---")
    tiene_codigo = input("¿Posee código de descuento? (s/n): ").strip().lower()
    
    monto_descuento = 0.0
    aplica_descuento = False

    if tiene_codigo in ["s", "si", "sí"]:
        codigo = input("Ingrese el código de descuento: ").strip().upper()
        if codigo == CODIGO_DESCUENTO or len(codigo) > 0:
            aplica_descuento = True
            monto_descuento = subtotal_neto * DESCUENTO_PORCENTAJE
            print(f" -> ¡Código válido! Se aplicó un 10% de descuento (-${monto_descuento:,.0f}).")
        else:
            print(" -> Código inválido. Se procede sin descuento.")
    else:
        print(" -> No se aplicó descuento.")

    # Cálculos finales
    neto_con_descuento = subtotal_neto - monto_descuento
    monto_iva = neto_con_descuento * IVA_PORCENTAJE
    total_a_pagar = neto_con_descuento + monto_iva

    # Emisión de Comprobante / Boleta
    print("\n" + "=" * 55)
    print(f"               BOLETA DE COMPRA")
    print(f"           Empresa: {NOMBRE_EMPRESA}")
    print("=" * 55)
    print(f"{'Artículo':<15} {'Cant.':<7} {'P. Neto U.':<12} {'Total Neto':<10}")
    print("-" * 55)

    for prod, cant in cantidades.items():
        if cant > 0:
            p_unit = PRECIOS[prod]
            t_prod = cant * p_unit
            print(f"{prod:<15} {cant:<7} ${p_unit:<11,.0f} ${t_prod:<9,.0f}")

    print("-" * 55)
    print(f"Subtotal Neto:                   ${subtotal_neto:>10,.0f}")
    if aplica_descuento:
        print(f"Descuento (10%):                -${monto_descuento:>10,.0f}")
        print(f"Neto con Descuento:              ${neto_con_descuento:>10,.0f}")
    print(f"IVA (19%):                       ${monto_iva:>10,.0f}")
    print("=" * 55)
    print(f"TOTAL A PAGAR:                   ${total_a_pagar:>10,.0f}")
    print("=" * 55)

if __name__ == "__main__":
    sistema_delivery()