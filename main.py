from recursos.libro_digital import LibroDigital
from recursos.revista_digital import RevistaDigital
from recursos.audio_libro import AudioLibro
from recursos.curso_virtual import CursoVirtual
from inventario_biblioteca import InventarioBiblioteca

def crear_recursos_ejemplo():
    """Crea instancias de ejemplo de cada tipo de recurso."""
    # Crear un libro digital
    libro = LibroDigital(
        codigo="LIB001",
        titulo="Python Avanzado",
        precio_base=29.99,
        autor="Juan Pérez",
        num_paginas=450  # Más de 300 páginas, aplica recargo
    )
    
    # Crear una revista digital
    revista = RevistaDigital(
        codigo="REV001",
        titulo="Ciencia Hoy",
        precio_base=9.99,
        edicion="Enero 2023",
        tema="Científico"  # Tema científico, aplica recargo
    )
    
    # Crear un audiolibro
    audio = AudioLibro(
        codigo="AUD001",
        titulo="El Principito",
        precio_base=14.99,
        duracion=125,  # Más de 120 minutos, aplica recargo
        narrador="María García"
    )
    
    # Crear un curso virtual
    curso = CursoVirtual(
        codigo="CUR001",
        titulo="Machine Learning desde Cero",
        precio_base=99.99,
        categoria="Tecnología",
        horas=20  # Más de 15 horas, aplica recargo
    )
    
    return libro, revista, audio, curso

def main():
    # Crear instancias de ejemplo
    print("=== CREANDO RECURSOS DE EJEMPLO ===\n")
    libro, revista, audio, curso = crear_recursos_ejemplo()
    
    # Crear inventario
    inventario = InventarioBiblioteca()
    
    # Agregar recursos al inventario
    for recurso in [libro, revista, audio, curso]:
        inventario.agregar_recurso(recurso)
        print(f"✅ Añadido: {recurso.obtener_tipo()} - {recurso.titulo}")
    
    # Mostrar información detallada de cada recurso
    print("\n=== INFORMACIÓN DETALLADA ===")
    print("-" * 50)
    for i, recurso in enumerate(inventario, 1):
        print(f"\n📌 Recurso #{i}:")
        print(recurso.mostrar_informacion())
        print("-" * 50)
    
    # Generar y mostrar reporte
    print("\n=== REPORTE DE INVENTARIO ===")
    print(inventario.generar_reporte())
    
    # Demostrar métodos mágicos
    print("\n=== MÉTODOS MÁGICOS ===")
    print(f"📚 Total de recursos: {len(inventario)}")
    print(f"🔍 Primer recurso: {inventario[0].obtener_tipo()} - {inventario[0].titulo}")

if __name__ == "__main__":
    main()
