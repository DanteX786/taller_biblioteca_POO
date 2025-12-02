from material import Material

class RevistaDigital(Material):
    """Clase que representa una revista digital en la biblioteca."""
    
    def __init__(self, codigo: str, titulo: str, precio_base: float, 
                 edicion: str, tema: str):
        super().__init__(codigo, titulo, precio_base)
        self.edicion = edicion
        self.tema = tema.lower()
    
    def calcular_costo_descarga(self) -> float:
        """Calcula el costo de descarga con 15% extra si es de tema científico."""
        costo = self.precio_base
        if self.tema == "científico":
            costo *= 1.15
        return round(costo, 2)
    
    def mostrar_informacion(self) -> str:
        """Muestra la información detallada de la revista."""
        return (f"Revista: {self.titulo}\n"
                f"Edición: {self.edicion}\n"
                f"Tema: {self.tema}\n"
                f"Código: {self.codigo}\n"
                f"Precio base: ${self.precio_base:,.2f}\n"
                f"Costo de descarga: ${self.calcular_costo_descarga():,.2f}")
    
    def obtener_tipo(self) -> str:
        """Devuelve el tipo de recurso."""
        return "Revista Digital"
