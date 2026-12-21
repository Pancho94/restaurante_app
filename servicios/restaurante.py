# Clase Restaurante: administra los productos y clientes


class Restaurante:
    def __init__(self, nombre):
        self.nombre = nombre
        self.productos = []  # lista de objetos Producto
        self.clientes = []   # lista de objetos Cliente

    def agregar_producto(self, producto):
        self.productos.append(producto)

    def registrar_cliente(self, cliente):
        self.clientes.append(cliente)

    def mostrar_productos(self):
        print(f"--- Productos de {self.nombre} ---")
        for producto in self.productos:
            print(producto)

    def mostrar_clientes(self):
        print(f"--- Clientes de {self.nombre} ---")
        for cliente in self.clientes:
            print(cliente)