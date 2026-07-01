from modelos.producto import Producto


class Bebida(Producto):
    def __init__(self, nombre, precio, volumen_ml, disponible=True):
        super().__init__(nombre, precio, disponible)
        self.volumen_ml = volumen_ml

    def mostrar_informacion(self):
        return (
            f"Bebida: {self.nombre} | "
            f"Volumen: {self.volumen_ml} ml | "
            f"Precio: ${self.obtener_precio():.2f}"
        )