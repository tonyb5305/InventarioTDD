class Inventario:

    def __init__(self):
        self.productos = {}

    def registrar_producto(
        self,
        nombre_producto,
        cantidad_disponible
    ):
        self.productos[nombre_producto] = cantidad_disponible

    def actualizar_cantidad(
        self,
        nombre_producto,
        cantidad_actualizada
    ):
        self.productos[nombre_producto] = cantidad_actualizada

    def consultar_producto(
        self,
        nombre_producto
    ):
        producto = self.productos[nombre_producto]

        return producto

    def listar_productos(self):

        lista_productos = list(self.productos.keys())

        return lista_productos