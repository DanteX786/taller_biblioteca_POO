from abc import ABC
from recurso_digital import RecursoDigital

class Material(RecursoDigital, ABC):
    """Clase base abstracta para todos los materiales de la biblioteca."""
    
    @staticmethod
    def validar_codigo(codigo: str) -> None:
        """Valida que el código no esté vacío."""
        if not codigo or not codigo.strip():
            raise ValueError("El código no puede estar vacío")
    
    @staticmethod
    def validar_precio(precio: float) -> None:
        """Valida que el precio no sea negativo."""
        if precio < 0:
            raise ValueError("El precio no puede ser negativo")
    
    def __init__(self, codigo: str, titulo: str, precio_base: float):
        """Inicializa un material con código, título y precio base."""
        self.validar_codigo(codigo)
        self.validar_precio(precio_base)
        
        self.codigo = codigo
        self.titulo = titulo
        self.precio_base = precio_base
    
    def __str__(self) -> str:
        """Representación en string del material."""
        return f"{self.codigo} – {self.titulo} (${self.precio_base:,.2f})"
