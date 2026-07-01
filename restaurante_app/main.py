from modelos.platillo import Platillo
from modelos.bebida import Bebida
from servicios.restaurante import Restaurante


# Función principal del programa
def main():

    # Crear el restaurante
    restaurante = Restaurante()

    # Crear objetos de tipo Platillo
    platillo1 = Platillo(
        "Volquetero Amazónico",
        6.50,
        "Almuerzo"
    )

    platillo2 = Platillo(
        "Muchines de yuca y papachina",
        5.00,
        "Desayuno"
    )

    # Crear objetos de tipo Bebida
    bebida1 = Bebida(
        "Jugo de Caña Artesanal",
        2.00,
        500
    )

    bebida2 = Bebida(
        "Guayusa y hierba luisa",
        1.75,
        400
    )

    # Agregar productos al restaurante
    restaurante.agregar_producto(platillo1)
    restaurante.agregar_producto(platillo2)
    restaurante.agregar_producto(bebida1)
    restaurante.agregar_producto(bebida2)

    # Mostrar todos los productos registrados
    restaurante.mostrar_productos()

    # Demostración de encapsulación
    print("\n========== PRUEBA DE ENCAPSULACIÓN ==========\n")

    print("Precio actual:", platillo1.obtener_precio())

    platillo1.cambiar_precio(7.25)

    print("Nuevo precio:", platillo1.obtener_precio())


if __name__ == "__main__":
    main()