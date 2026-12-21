# Punto de arranque del programa
# Importamos las clases desde sus archivos
from modelos.producto import Producto
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante

# Creamos el restaurante
cevicheria = Restaurante("Cevichería El antonio")

# Creamos productos y clientes
producto1 = Producto("Ceviche de camarón", "Plato fuerte", 7.50)
producto2 = Producto("Encebollado", "Sopa", 2.00)
producto3 = Producto("Jugo de maracuyá", "Bebida", 2.50)
cliente1 = Cliente("Jenny Gonzabay", "09997412576")
cliente2 = Cliente("Jose pozo", "0986971206")

# Aplicamos un descuento a un producto
producto2.aplicar_descuento(10)

# Los agregamos al servicio principal
for p in (producto1, producto2, producto3):
    cevicheria.agregar_producto(p)
cevicheria.registrar_cliente(cliente1)
cevicheria.registrar_cliente(cliente2)

# Mostramos la información en consola
cevicheria.mostrar_productos()
cevicheria.mostrar_clientes()