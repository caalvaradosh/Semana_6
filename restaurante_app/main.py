from modelos.platillo import Platillo
from modelos.bebida import Bebida
from servicios.restaurante import Restaurante


def main():
    restaurante = Restaurante()

    platillo1 = Platillo("Volquetero amazónico", 6.50, "Almuerzo")
    platillo2 = Platillo("Muchines de yuca", 5.00, "Desayuno")

    bebida1 = Bebida("Jugo de caña", 2.00, 500)
    bebida2 = Bebida("Guayusa", 1.00, 400)

    restaurante.agregar_producto(platillo1)
    restaurante.agregar_producto(platillo2)
    restaurante.agregar_producto(bebida1)
    restaurante.agregar_producto(bebida2)

    restaurante.mostrar_productos()

    print("\n=== Prueba de Encapsulación ===")
    print("Precio anterior:", platillo1.obtener_precio())
    platillo1.cambiar_precio(7.00)
    print("Precio actualizado:", platillo1.obtener_precio())


if __name__ == "__main__":
    main()