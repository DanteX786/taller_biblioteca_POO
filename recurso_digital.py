from abc import ABC, abstractmethod

class RecursoDigital(ABC):
    """Interfaz que define el contrato para cualquier recurso digital."""
    
    @abstractmethod
    def mostrar_informacion(self) -> str:
        """Muestra la información del recurso."""
        pass
    
    @abstractmethod
    def calcular_costo_descarga(self) -> float:
        """Calcula el costo de descarga del recurso."""
        pass
    
    @abstractmethod
    def obtener_tipo(self) -> str:
        """Devuelve el tipo de recurso."""
        pass
