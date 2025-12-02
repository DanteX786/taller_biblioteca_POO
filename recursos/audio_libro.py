from material import Material

class AudioLibro(Material):
    """Clase que representa un audiolibro en la biblioteca."""
    
    def __init__(self, codigo: str, titulo: str, precio_base: float, 
                 duracion: int, narrador: str):
        super().__init__(codigo, titulo, precio_base)
        self.duracion = duracion  # en minutos
        self.narrador = narrador
    
    def calcular_costo_descarga(self) -> float:
        """Calcula el costo de descarga con 20% extra si dura más de 120 minutos."""
        costo = self.precio_base
        if self.duracion > 120:
            costo *= 1.20
        return round(costo, 2)
    
    def mostrar_informacion(self) -> str:
        """Muestra la información detallada del audiolibro."""
        return (f"Audiolibro: {self.titulo}\n"
                f"Narrador: {self.narrador}\n"
                f"Duración: {self.duracion} minutos\n"
                f"Código: {self.codigo}\n"
                f"Precio base: ${self.precio_base:,.2f}\n"
                f"Costo de descarga: ${self.calcular_costo_descarga():,.2f}")
    
    def obtener_tipo(self) -> str:
        """Devuelve el tipo de recurso."""
        return "Audiolibro"
