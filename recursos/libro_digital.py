from material import Material

class LibroDigital(Material):
    """Clase que representa un libro digital en la biblioteca."""
    
    def __init__(self, codigo: str, titulo: str, precio_base: float, 
                 autor: str, num_paginas: int):
        super().__init__(codigo, titulo, precio_base)
        self.autor = autor
        self.num_paginas = num_paginas
    
    def calcular_costo_descarga(self) -> float:
        """Calcula el costo de descarga con un 10% extra si tiene más de 300 páginas."""
        costo = self.precio_base
        if self.num_paginas > 300:
            costo *= 1.10
        return round(costo, 2)
    
    def mostrar_informacion(self) -> str:
        """Muestra la información detallada del libro."""
        return (f"Libro: {self.titulo}\n"
                f"Autor: {self.autor}\n"
                f"Páginas: {self.num_paginas}\n"
                f"Código: {self.codigo}\n"
                f"Precio base: ${self.precio_base:,.2f}\n"
                f"Costo de descarga: ${self.calcular_costo_descarga():,.2f}")
    
    def obtener_tipo(self) -> str:
        """Devuelve el tipo de recurso."""
        return "Libro Digital"
