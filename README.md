# Sistema de gestión de la Cevichería El Pelícano

*Estudiante:* Antonio Francisco Pozo Zambrano
SEGUNDO SEMESTRE EN LINEA " D"

## Descripción del sistema

Sistema básico en Python que registra los productos y los clientes de una cevichería y muestra su información en consola, aplicando Programación Orientada a Objetos.

## Estructura del proyecto


restaurante_app/
├── modelos/
│   ├── producto.py
│   └── cliente.py
├── servicios/
│   └── restaurante.py
└── main.py


- *modelos/producto.py*: clase Producto.
- *modelos/cliente.py*: clase Cliente.
- *servicios/restaurante.py*: clase Restaurante, que administra productos y clientes.
- *main.py*: punto de arranque; crea los objetos y ejecuta los métodos.

## Clases principales

- Producto: atributos nombre, categoria, precio; método aplicar_descuento() y __str__().
- Cliente: atributos nombre, telefono; método __str__().
- Restaurante: guarda listas de productos y clientes; métodos agregar_producto(), registrar_cliente(), mostrar_productos() y mostrar_clientes().

## Cómo ejecutarlo

bash
cd restaurante_app
python main.py


## Salida esperada


--- Productos de Cevichería El Antonio ---
Ceviche de camarón (Plato fuerte) - $7.50
Encebollado (Sopa) - $2.60
Jugo de maracuyá (Bebida) - $2.50
--- Clientes de Cevichería El antonio ---
Cliente: Jenny Gonzabay | Tel: 09997412576
Cliente: Jose Pozo | Tel: 0986971206

## Reflexión

Dividir el programa en módulos hace que cada archivo tenga una sola responsabilidad: los modelos describen los datos y el servicio los administra. Así el código es más fácil de leer, de corregir y de ampliar sin romper otras partes.
