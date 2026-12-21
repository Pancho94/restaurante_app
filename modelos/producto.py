# Clase Producto: representa un plato o bebida de la cevichería


class Producto:
    def __init__(self, nombre, categoria, precio):
        # Atributos del producto
        self.nombre = nombre
        self.categoria = categoria
        self.precio = precio

    # Método: baja el precio según un porcentaje de descuento
    def aplicar_descuento(self, porcentaje):
        self.precio = self.precio - self.precio * porcentaje / 100

    # Texto con el que se imprime el objeto
    def __str__(self):
        return f"{self.nombre} ({self.categoria}) - ${self.precio:.2f}"