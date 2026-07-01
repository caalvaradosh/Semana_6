from modelos.producto import Producto


# Clase hija que representa una bebida
class Bebida(Producto):

    def __init__(self, bebida, precio, volumen_ml, disponible=True):
        super().__init__(bebida, precio, disponible)
        self.volumen_ml = volumen_ml

    # Polimorfismo: sobrescribe el método de la clase padre
    def mostrar_informacion(self):
        return (
            super().mostrar_informacion()
            + f" | Volumen: {self.volumen_ml} ml"
        )