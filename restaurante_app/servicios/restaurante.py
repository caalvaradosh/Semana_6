# Clase que administra los productos del restaurante

class Restaurante:

    def __init__(self):
        self.productos = []

    # Agrega un producto a la lista
    def agregar_producto(self, producto):
        self.productos.append(producto)

    # Recorre la lista y demuestra el polimorfismo
    def mostrar_productos(self):

        print("\n========== MENÚ DEL RESTAURANTE ==========\n")

        for producto in self.productos:
            print(producto.mostrar_informacion())