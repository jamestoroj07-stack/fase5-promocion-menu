def calcular_precio_final(precio_base, categoria, categoria_objetivo, umbral_precio):
    """Calcula el precio final aplicando 15% de descuento si cumple ambas condiciones."""
    if categoria == categoria_objetivo and precio_base > umbral_precio:
        return precio_base * 0.85
    return precio_base


def procesar_menu(menu, categoria_objetivo, umbral_precio):
    """Recorre la matriz del menú e imprime base, final y estado de la promoción."""
    print("=" * 72)
    print(f"Categoría objetivo: {categoria_objetivo} | Umbral: {umbral_precio}")
    print("=" * 72)

    for producto in menu:
        nombre = producto[0]
        categoria = producto[1]
        precio_base = producto[2]

        precio_final = calcular_precio_final(
            precio_base, categoria, categoria_objetivo, umbral_precio
        )

        if precio_final < precio_base:
            estado = "Descuento del 15% aplicado"
        else:
            estado = "Precio base conservado"

        print(
            f"Producto: {nombre} | Base: {precio_base:.2f} | "
            f"Final: {precio_final:.2f} | {estado}"
        )


def main():
    menu = [
        ["Arroz con Pollo", "Platos Fuertes", 28000.0],
        ["Sopa de Verduras", "Entradas", 12000.0],
        ["Jugo de Maracuyá", "Bebidas", 6500.0],
        ["Salmón a la Plancha", "Platos Fuertes", 42000.0],
        ["Flan de Caramelo", "Postres", 11000.0],
        ["Cazuela de Mariscos", "Platos Fuertes", 22000.0],
        ["Limonada Natural", "Bebidas", 5000.0],
    ]

    categoria_objetivo = "Platos Fuertes"
    umbral_precio = 25000.0

    procesar_menu(menu, categoria_objetivo, umbral_precio)


if __name__ == "__main__":
    main()