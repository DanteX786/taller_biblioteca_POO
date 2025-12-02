from material import Material

class CursoVirtual(Material):
    """Clase que representa un curso virtual en la biblioteca."""
    
    def __init__(self, codigo: str, titulo: str, precio_base: float, 
                 categoria: str, horas: int):
        super().__init__(codigo, titulo, precio_base)
        self.categoria = categoria
        self.horas = horas
    
    def calcular_costo_descarga(self) -> float:
        """Calcula el costo de descarga con 25% extra si dura más de 15 horas."""
        costo = self.precio_base
        if self.horas > 15:
            costo *= 1.25
        return round(costo, 2)
    
    def mostrar_informacion(self) -> str:
        """Muestra la información detallada del curso virtual."""
        return (f"Curso Virtual: {self.titulo}\n"
                f"Categoría: {self.categoria}\n"
                f"Duración: {self.horas} horas\n"
                f"Código: {self.codigo}\n"
                f"Precio base: ${self.precio_base:,.2f}\n"
                f"Costo de descarga: ${self.calcular_costo_descarga():,.2f}")
    
    def obtener_tipo(self) -> str:
        """Devuelve el tipo de recurso."""
        return "Curso Virtual"
