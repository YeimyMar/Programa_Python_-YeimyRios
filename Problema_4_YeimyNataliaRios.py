#=============================================================
# UNIVERSIDAD NACIONAL ABIERTA Y A DISTANCIA (UNAD)
# Curso: Fundamentos de Programación - Código: 213022
# Fase 5 - Evaluación Final POA
# Problema 4: Videoteca Digital
# Estudiante: Yeimy Natalia Ríos Martínez
# ==============================================================

# 1. MATRIZ DE DATOS (Mínimo 7 títulos)
# Formato: [Título, Año de lanzamiento, Calificación, Género]
videoteca = [
    ["Inception", 2010, 9.0, "Ciencia Ficción"],
    ["El Padrino", 1972, 9.5, "Drama"],
    ["Interstellar", 2014, 8.5, "Ciencia Ficción"],
    ["Dune", 2021, 8.0, "Ciencia Ficción"],
    ["Parasite", 2019, 8.6, "Suspenso"],
    ["Titanic", 1997, 7.8, "Romance"],
    ["Oppenheimer", 2023, 8.9, "Drama"]
]

# 2. PARÁMETROS DE FILTRADO
UMBRAL_CALIFICACION = 8.0
ANIO_LIMITE = 2015

# 3. MÓDULO (FUNCIÓN) PARA CONTAR TÍTULOS
def contar_titulos_populares(matriz, umbral, anio_limite):
    """
    Recorre la matriz y cuenta cuántos títulos cumplen       simultáneamente
    con la calificación mínima y el año de lanzamiento mínimo.
    """
    contador = 0
    
    # Estructura repetitiva para recorrer la matriz
    for pelicula in matriz:
        título = pelicula[0]
        anio = pelicula[1]
        calificacion = pelicula[2]
        genero = pelicula[3]
        
        # Condicional compuesto con operador lógico AND
        if calificacion >= umbral and anio >= anio_limite:
            contador += 1
            
    return contador

# 4. PUNTO DE ENTRADA Y SALIDA
if __name__ == "__main__":
    print("==================================================")
    print("   ANÁLISIS DE POPULARIDAD Y ACTUALIDAD")
    print("   VIDEO TECA DIGITAL")
    print("==================================================")
    print(f"Criterios de búsqueda:")
    print(f"- Calificación mayor o igual a: {UMBRAL_CALIFICACION}")
    print(f"- Año de lanzamiento mayor o igual a: {ANIO_LIMITE}\n")
    
    # Llamado a la función
    total_populares = contar_titulos_populares(videoteca, UMBRAL_CALIFICACION, ANIO_LIMITE)
    
    print(f"RESULTADO: Se encontraron {total_populares} títulos que cumplen con ambos criterios.")
    print("==================================================")


