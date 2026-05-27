# ============================================
# Gestión de precios de un menú de restaurante
# ============================================

# Matriz del menú:
# [Nombre del Producto, Categoría, Precio Base]

menu = [
    ["Hamburguesa Especial", "Comida Rápida", 25000],
    ["Pizza Hawaiana", "Comida Rápida", 32000],
    ["Ensalada César", "Saludable", 18000],
    ["Salmón a la Plancha", "Mariscos", 45000],
    ["Pasta ", "Italiana", 28000],
    ["Jugo Natural", "Bebidas", 12000]
]

# Categoría objetivo para la promoción
categoria_objetivo = "Comida Rápida"

# Umbral mínimo para aplicar descuento
umbral_precio = 20000

# Porcentaje de descuento
descuento = 0.15


# ------------------------------------------------
# Función para calcular el precio final del producto
# ------------------------------------------------
def calcular_precio_final(categoria, precio_base):
    """
    Aplica un 15% de descuento si:
    - La categoría coincide con la categoría objetivo
    - El precio base es mayor al umbral definido
    """

    if categoria == categoria_objetivo and precio_base > umbral_precio:
        precio_final = precio_base - (precio_base * descuento)
    else:
        precio_final = precio_base

    return precio_final


# ------------------------
# Mostrar resultados
# ------------------------
print("===== MENÚ DEL RESTAURANTE =====\n")

for producto in menu:
    nombre = producto[0]
    categoria = producto[1]
    precio_base = producto[2]

    precio_final = calcular_precio_final(categoria, precio_base)

    print(f"Producto: {nombre}")
    print(f"Categoría: {categoria}")
    print(f"Precio Base: ${precio_base:,.0f}")
    print(f"Precio Final: ${precio_final:,.0f}")
    print("-" * 40)