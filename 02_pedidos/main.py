"""# Ejercicio 2 — Dos clases y dos módulos
- `producto.py`: clase Producto; nombre y precio > 0; `mostrar_info()`.
- `pedido.py`: `from producto import Producto`; clase Pedido con cliente y lista `_productos`; `agregar_producto(producto)` valida `isinstance(producto, Producto)`, `calcular_total()` suma precios, `mostrar_resumen()` devuelve texto.
- `main.py`: crea 2 productos y 1 pedido; agrega, muestra total y resumen.
- `test_pedido.py`: al menos 3 tests (total de dos productos, pedido vacío, rechazo de tipo incorrecto).
**Decisión de diseño:** para un producto con precio no válido, usa `raise ValueError`. Para un elemento que no es Producto, usa `raise TypeError`."""

"""Implementación individual: consulta Instrucciones.md y escribe todo el código desde cero."""

#empezemos a hacer el main.py
from producto import Producto
from pedido import Pedido

#este es el main.py
if __name__ == "__main__":
    # Crear dos productos
    producto1 = Producto("Camiseta", 20.0)
    producto2 = Producto("Pantalón", 35.0)

    # Crear un pedido para un cliente
    pedido = Pedido("Juan Pérez")

    # Agregar productos al pedido
    pedido.agregar_producto(producto1)
    pedido.agregar_producto(producto2)

    # Mostrar el total del pedido
    total = pedido.calcular_total()
    print(f"Total del pedido: ${total:.2f}")

    # Mostrar el resumen del pedido
    resumen = pedido.mostrar_resumen()
    print("\nResumen del pedido:")
    print(resumen)