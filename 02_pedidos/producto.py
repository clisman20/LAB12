"""Implementación individual: consulta Instrucciones.md y escribe todo el código desde cero."""
#aqui vamos a hacer el producto.py
"""Clase Producto que representa un producto con nombre y precio."""
class Producto:
    def __init__(self, nombre, precio):
        if precio <= 0:
            raise ValueError("El precio debe ser mayor que cero.")
        self.nombre = nombre
        self.precio = precio

    def mostrar_info(self):
        """Devuelve una cadena con la información del producto."""
        return f"Producto: {self.nombre} | Precio: ${self.precio:.2f}"