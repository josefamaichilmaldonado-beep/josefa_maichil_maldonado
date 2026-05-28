import math

# -----------------------------------
# FUNCIÓN 1: Calcular descuento cine
# -----------------------------------
def calcular_descuento(cantidad_entradas):
    precio_base = 10

    if cantidad_entradas >= 5:
        descuento = 0.25
    elif cantidad_entradas >= 3:
        descuento = 0.15
    else:
        descuento = 0

    total = cantidad_entradas * precio_base
    total_con_descuento = total - (total * descuento)

    return total_con_descuento


# -----------------------------------
# FUNCIÓN 2: Calcular área triángulo
# -----------------------------------
def calcular_area_triangulo(lado):
    area = (math.sqrt(3) * lado * lado) / 4
    return area


# -----------------------------------
# FUNCIÓN 3: Mostrar menú
# -----------------------------------
def mostrar_menu():
    print("\n--- MENÚ PINGÜE SOFT ---")
    print("1. Calcular descuento por entradas al cine")
    print("2. Calcular área de un triángulo equilátero")
    print("3. Salir")


# -----------------------------------
# PROGRAMA PRINCIPAL
# -----------------------------------
def main():
    while True:
        mostrar_menu()
        opcion = input("Seleccione una opción (1-3): ")

        if opcion == "1":
            cantidad = int(input("Ingrese la cantidad de entradas: "))
            total = calcular_descuento(cantidad)
            print("Total a pagar: $", total)

        elif opcion == "2":
            lado = float(input("Ingrese la longitud del lado: "))
            area = calcular_area_triangulo(lado)
            print("Área del triángulo:", area)

        elif opcion == "3":
            print("Saliendo del programa...")
            break

        else:
            print("Opción inválida. Debe elegir 1, 2 o 3.")


# Ejecutar programa
main()