from modelos.producto import Producto


class Platillo(Producto):
    def __init__(self, nombre, precio, tipo_platillo, disponible=True):
        super().__init__(nombre, precio, disponible)
        self.tipo_platillo = tipo_platillo

    def mostrar_informacion(self):
        return (
            f"Platillo: {self.nombre} | "
            f"Tipo: {self.tipo_platillo} | "
            f"Precio: ${self.obtener_precio():.2f}"
        )