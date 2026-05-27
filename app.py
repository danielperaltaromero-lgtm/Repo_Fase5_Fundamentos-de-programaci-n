# Matriz: [Título, Año de Lanzamiento, Calificación (1-10), Género]
videoteca = [
    ["Inception", 2010, 8.8, "Sci-Fi"],
    ["Interstellar", 2014, 9.0, "Sci-Fi"],
    ["Avatar 2", 2022, 7.8, "Sci-Fi"],
    ["Parasite", 2019, 8.6, "Drama"],
    ["John Wick 4", 2023, 7.5, "Acción"],
    ["Oppenheimer", 2023, 8.9, "Drama"],
    ["Fast X", 2023, 6.5, "Acción"]
]

# Función para contar y listar títulos que cumplen criterios
def filtrar_titulos(matriz, umbral_calificacion, año_minimo):
    resultados = []

    for titulo, año, calificacion, genero in matriz:
        if calificacion >= umbral_calificacion and año >= año_minimo:
            resultados.append(titulo)

    return resultados


# Parámetros
umbral_calificacion = 8.0
año_minimo = 2018

# Obtener resultados
titulos_filtrados = filtrar_titulos(videoteca, umbral_calificacion, año_minimo)

# Salida
print("Títulos que cumplen los criterios:")
for t in titulos_filtrados:
    print("-", t)

print("\nCantidad total:", len(titulos_filtrados))