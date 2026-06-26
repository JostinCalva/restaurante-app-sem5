# Punto de entrada del programa.

from modelos.producto import Producto
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante


# Crear restaurante
mi_restaurante = Restaurante("Restaurante La Buena Mesa")


# Crear productos
producto1 = Producto(
    "Pizza Familiar",
    15.50,
    "Plato Principal",
    True
)

producto2 = Producto(
    "Jugo Natural",
    3.25,
    "Bebida",
    True
)

# Crear clientes
cliente1 = Cliente(
    "Juan Pérez",
    25,
    "0991234567",
    True
)

cliente2 = Cliente(
    "María López",
    31,
    "0987654321",
    False
)

# Agregar productos
mi_restaurante.agregar_producto(producto1)
mi_restaurante.agregar_producto(producto2)

# Agregar clientes
mi_restaurante.agregar_cliente(cliente1)
mi_restaurante.agregar_cliente(cliente2)

# Mostrar información
print("=" * 45)
print(f"SISTEMA DEL {mi_restaurante.nombre.upper()}")
print("=" * 45)

mi_restaurante.mostrar_productos()
mi_restaurante.mostrar_clientes()