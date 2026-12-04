
# FASE 5 - FUNDAMENTOS DE PROGRAMACION
# PROBLEMA 3: CONTROL DE INVENTARIO

# 1. Crear la matriz de inventario
inventario = [
    ["A001", "Balones", 5, 10],
    ["A002", "Conos", 20, 10],
    ["A003", "Petos", 3, 8],
    ["A004", "Guantes", 6, 12],
    ["A005", "Medias", 15, 10]
]


# 2. Funcion para calcular el reabastecimiento
def calcular_reabastecimiento(stock_actual, stock_minimo):

    if stock_actual < stock_minimo:
        cantidad_pedir = stock_minimo - stock_actual
    else:
        cantidad_pedir = 0

    return cantidad_pedir


# 3. Mostrar los resultados
print("====================================")
print("     CONTROL DE INVENTARIO")
print("====================================")

for articulo in inventario:

    codigo = articulo[0]
    nombre = articulo[1]
    stock_actual = articulo[2]
    stock_minimo = articulo[3]

    cantidad = calcular_reabastecimiento(
        stock_actual, stock_minimo
    )

    print("------------------------------------")
    print("Codigo:", codigo)
    print("Articulo:", nombre)
    print("Stock actual:", stock_actual)
    print("Stock minimo:", stock_minimo)
    print("Cantidad a solicitar:", cantidad)

print("------------------------------------")
print("Proceso finalizado.")
