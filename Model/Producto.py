class Producto:
    """
    Clase que representa un Producto (la entidad del Modelo).
    Sus atributos corresponden a las columnas de la tabla 'productos' en MySQL.
    """
    def __init__(self, id=None, nombre=None, precio=None):
        self.id = id
        self.nombre = nombre
        self.precio = precio

    def __str__(self):
        """Representación legible del objeto para la Capa de Presentación."""
        return f"ID: {self.id} | Nombre: {self.nombre} | Precio: ${self.precio}"

    def to_tuple(self):
        """Convierte los atributos a una tupla, útil para inserción en la DB."""
        return (self.nombre, self.precio)