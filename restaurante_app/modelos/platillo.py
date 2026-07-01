from modelos.producto import Producto


# Clase hija que representa un platillo
class Platillo(Producto):

    def __init__(self, platillo, precio, tipo_platillo, disponible=True):
        super().__init__(platillo, precio, disponible)
        self.tipo_platillo = tipo_platillo

    # Polimorfismo: sobrescribe el método de la clase padre
    def mostrar_informacion(self):
        return (
            super().mostrar_informacion()
            + f" | Tipo de platillo: {self.tipo_platillo}"
        )