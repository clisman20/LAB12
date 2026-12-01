"""Pega aquí TU implementación del prelaboratorio y amplíala durante el laboratorio.

No hay solución base ni métodos por completar: recupera tu archivo propio.
"""
class Libro:
    def __init__(self, titulo, autor, anio):
        self.titulo = titulo
        self.autor = autor
        self.anio = anio
        self._disponible = True

    def prestar(self):
        if self._disponible:
            self._disponible = False
            return True
        return False

    def devolver(self):
        self._disponible = True

    def mostrar_info(self):
        estado = "Disponible" if self._disponible else "Prestado"
        return f"Título: {self.titulo} | Autor: {self.autor} | Estado: {estado}"


class Biblioteca:
    def __init__(self):
        self.libros = []

    def agregar_libro(self, libro):
        self.libros.append(libro)

    def buscar_por_titulo(self, titulo):
        for libro in self.libros:
            if libro.titulo.lower() == titulo.lower():
                return libro
        return None


# --- Pruebas obligatorias ---
if __name__ == "__main__":
    # a. Crear una Biblioteca y tres objetos Libro diferentes
    biblioteca = Biblioteca()
    libro1 = Libro("Cien años de soledad", "Gabriel García Márquez", 1967)
    libro2 = Libro("1984", "George Orwell", 1949)
    libro3 = Libro("El Principito", "Antoine de Saint-Exupéry", 1943)

    # b. Agregar los tres libros al catálogo
    biblioteca.agregar_libro(libro1)
    biblioteca.agregar_libro(libro2)
    biblioteca.agregar_libro(libro3)

    # c. Buscar un libro por su título, verificar que fue encontrado y mostrar su información
    libro_buscado = biblioteca.buscar_por_titulo("1984")
    if libro_buscado is not None:
        print("Libro encontrado:")
        print(libro_buscado.mostrar_info())
    else:
        print("No se encontró el libro.")

    # d. Prestarlo, mostrar nuevamente la información y comprobar que cambió a «Prestado»
    libro_buscado.prestar()
    print("\nTras el primer préstamo:")
    print(libro_buscado.mostrar_info())

    # e. Intentar prestarlo otra vez: no debe producirse un segundo préstamo
    prestamo_exitoso = libro_buscado.prestar()
    print("\nIntento de segundo préstamo:")
    if not prestamo_exitoso:
        print("Operación rechazada: el libro ya está prestado.")
    print(libro_buscado.mostrar_info())

    # f. Devolverlo y comprobar que su estado es Disponible
    libro_buscado.devolver()
    print("\nTras devolver el libro:")
    print(libro_buscado.mostrar_info())

    # g. Buscar un título inexistente y comprobar que se obtiene None
    inexistente = biblioteca.buscar_por_titulo("Don Quijote de la Mancha")
    print("\nBúsqueda de título inexistente:", inexistente)
# para agregar 2 metodos mas: listar libros disponibls y prestar un libro por título, debemos agregar los siguientes métodos a la clase Biblioteca:
class Biblioteca:
    def __init__(self):
        self.libros = []
    def listar_libros_disponibles(self):
        desponibles = []
        for libro in self.libros:
            if libro._disponible:
                desponibles.append(libro)
        return desponibles

    def prestar_libro_por_titulo(self, titulo):
        libro = self.buscar_por_titulo(titulo)
        if libro is None:
            return False
        if libro.prestar():
            return True
        return False