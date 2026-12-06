# ==============================================================================
# Nombre del estudiante: Julieth Paola Mozo Ibarra
# Grupo: 213022_140
# Programa: Ingeniería de Sistemas
# Código fuente: autoría propia
# Fase 5 - Evaluación Final POA
# Problema 3: Control de Reabastecimiento de Inventario
# ==============================================================================

def calcular_pedido(stock_actual, stock_minimo):
    """
    Determina la cantidad exacta a pedir para un artículo según su stock.
    """
    if stock_actual < stock_minimo:
        cantidad_a_pedir = stock_minimo - stock_actual
    else:
        cantidad_a_pedir = 0
    return cantidad_a_pedir


def generar_informe_reabastecimiento(matriz_inventario):
    """
    Recorre la matriz de inventario y muestra el nombre de cada artículo
    junto con la cantidad exacta que debe solicitarse.
    """
    print("=" * 55)
    print("       INFORME DE REABASTECIMIENTO DE INVENTARIO       ")
    print("=" * 55)
    print(f"{'Artículo':<30} | {'Cantidad a Solicitar':>20}")
    print("-" * 55)

    # Estructura repetitiva para recorrer cada fila de la matriz
    for fila in matriz_inventario:
        codigo = fila[0]
        nombre = fila[1]
        stock_actual = fila[2]
        stock_minimo = fila[3]

        # Llamado a la función modular
        pedido = calcular_pedido(stock_actual, stock_minimo)

        print(f"{nombre:<30} | {pedido:>15} unid.")

    print("=" * 55)


def main():
    # Matriz inicial con al menos 5 artículos
    # Formato: [Código del artículo, Nombre del artículo, Stock actual, Stock mínimo requerido]
    inventario = [
        ["ART-01", "Jugo Néctar Caja x24", 12, 30],
        ["ART-02", "Agua Botella 600ml Paq", 45, 40],
        ["ART-03", "Gaseosa 1.5L Paq x6", 8, 25],
        ["ART-04", "Malta Botella 330ml x24", 20, 20],
        ["ART-05", "Bebida Cítrica 400ml x12", 5, 18]
    ]

    # Ejecución del reporte
    generar_informe_reabastecimiento(inventario)


# Punto de entrada del programa
if __name__ == "__main__":
    main()