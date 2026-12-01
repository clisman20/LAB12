"""Implementación individual: consulta Instrucciones.md y escribe todo el código desde cero."""
#aqui vamos a hacer el pedido.py
from producto import Producto
"""Clase Pedido que representa un pedido de productos para un cliente."""
class Pedido:
    def __init__(self, cliente):
        self.cliente = cliente
        self._productos = []

    def agregar_producto(self, producto):
        """Agrega un producto al pedido si es una instancia de Producto."""
        if not isinstance(producto, Producto):
            raise TypeError("El elemento agregado debe ser una instancia de Producto.")
        self._productos.append(producto)

    def calcular_total(self):
        """Calcula el total del pedido sumando los precios de los productos."""
        return sum(producto.precio for producto in self._productos)

    def mostrar_resumen(self):
        """Devuelve un resumen del pedido con el cliente y los productos."""
        resumen = f"Cliente: {self.cliente}\nProductos:\n"
        for producto in self._productos:
            resumen += f"- {producto.mostrar_info()}\n"
        resumen += f"Total: ${self.calcular_total():.2f}"
        return resumen