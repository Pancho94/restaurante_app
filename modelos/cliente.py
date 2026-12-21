# Clase Cliente: representa a una persona que visita la cevichería


class Cliente:
    def __init__(self, nombre, telefono):
        # Atributos del cliente
        self.nombre = nombre
        self.telefono = telefono

    def __str__(self):
        return f"Cliente: {self.nombre} | Tel: {self.telefono}"