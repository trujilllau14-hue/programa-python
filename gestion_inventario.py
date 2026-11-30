# ====================================================
# Fase 5 - Evaluación Final POA — Curso: Fundamentos de Programación
# Problema 3: Gestión de inventario y solicitud de reabastecimiento
# Estudiante: [Tu Nombre Completo]
# Grupo: [Tu Grupo]
# Fecha: 24 de noviembre de 2026
# ====================================================

# ----------------------------------------------------
# PASO 1: DEFINICIÓN DE DATOS — Matriz de inventario
# Formato por fila: [Código, Nombre, Stock Actual, Stock Mínimo]
# ----------------------------------------------------
inventario = [
    ["ART001", "Arroz", 15, 20],
    ["ART002", "Aceite", 30, 25],
    ["ART003", "Azúcar", 8, 15],
    ["ART004", "Café", 25, 20],
    ["ART005", "Pan", 12, 30]
]

# ----------------------------------------------------
# PASO 2: DEFINICIÓN DE FUNCIÓN
# Objetivo: Calcular la cantidad a pedir de un artículo
# ----------------------------------------------------
def calcular_cantidad_pedido(stock_actual, stock_minimo):
    """
    Función que compara el stock actual con el stock mínimo
    y retorna la cantidad de unidades que deben solicitarse.
    Si el stock actual es suficiente, retorna 0.
    """
    if stock_actual < stock_minimo:
        cantidad = stock_minimo - stock_actual
        return cantidad
    else:
        return 0

# ----------------------------------------------------
# PASO 3: SALIDA DE RESULTADOS
# Recorrer la matriz y mostrar informe final
# ----------------------------------------------------
print("=" * 60)
print("        SISTEMA DE GESTIÓN DE INVENTARIO")
print("     Solicitud de reabastecimiento de artículos")
print("=" * 60)
print(f"{'N°':<3} {'Artículo':<15} {'Stock Actual':>12} {'Mínimo Req.':>12} {'A Pedir':>12}")
print("-" * 60)

# Contador para numerar los artículos
contador = 1

# Recorrer cada fila de la matriz
for articulo in inventario:
    codigo, nombre, actual, minimo = articulo
    cantidad_pedir = calcular_cantidad_pedido(actual, minimo)
    
    # Mostrar línea con los datos del artículo
    print(f"{contador:<3} {nombre:<15} {actual:>12} {minimo:>12} {cantidad_pedir:>12}")
    contador = contador + 1

print("-" * 60)
print(f"Total de artículos evaluados: {len(inventario)}")
print("=" * 60)
print("Proceso finalizado exitosamente.")
