from typing import List
from recurso_digital import RecursoDigital

class InventarioBiblioteca:
    """Clase que gestiona el inventario de recursos digitales de la biblioteca."""
    
    def __init__(self):
        """Inicializa un inventario vacío."""
        self._recursos: List[RecursoDigital] = []
    
    def agregar_recurso(self, recurso: RecursoDigital) -> None:
        """Agrega un recurso al inventario."""
        self._recursos.append(recurso)
    
    def listar_recursos(self) -> List[RecursoDigital]:
        """Devuelve una lista con todos los recursos del inventario."""
        return self._recursos.copy()
    
    def __len__(self) -> int:
        """Devuelve la cantidad de recursos en el inventario."""
        return len(self._recursos)
    
    def __getitem__(self, index: int) -> RecursoDigital:
        """Permite acceder a los recursos mediante índices."""
        return self._recursos[index]
    
    def generar_reporte(self) -> str:
        """Genera un reporte con todos los recursos y el total de costos."""
        reporte = []
        total = 0.0
        
        for recurso in self._recursos:
            costo = recurso.calcular_costo_descarga()
            total += costo
            reporte.append(
                f"{recurso.obtener_tipo()}: {recurso.titulo} - "
                f"Costo: ${costo:,.2f}"
            )
        
        reporte.append(f"\nTOTAL GENERAL: ${total:,.2f}")
        return "\n".join(reporte)
