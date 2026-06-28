# Actividad guiada B y C

from grid_search import load_grid_from_text, bfs_grid, astar_grid, render_grid_with_path

MAPA_1 = """
S....
.##..
...#.
.#..G
"""

MAPA_2 = """
S...#
.#.#.
.#...
...#G
"""

def ejecutar_comparativa(nombre_mapa, texto_mapa):
    """
    Ejecuta y compara BFS vs A* para un mapa dado.
    """
    print(f"\n{'='*20} ANALIZANDO: {nombre_mapa} {'='*20}")
    cuadricula = load_grid_from_text(texto_mapa)
    
    # 1. Ejecutar BFS
    print("\n>>> PROBANDO BFS")
    camino_bfs = bfs_grid(cuadricula, debug=False)
    costo_bfs = len(camino_bfs)
    print(f"Costo del camino BFS (pasos): {costo_bfs}")
    
    # 2. Ejecutar A*
    print("\n>>> PROBANDO A*")
    camino_astar = astar_grid(cuadricula, debug=False)
    costo_astar = len(camino_astar)
    print(f"Costo del camino A* (pasos): {costo_astar}")
    
    # 3. Comparación y Renderizado
    print("\n>>> RESULTADOS:")
    if costo_bfs == costo_astar:
        print(f"✓ Ambos algoritmos encontraron un camino óptimo de {costo_bfs} pasos.")
        print(render_grid_with_path(cuadricula, camino_astar))
    else:
        print("¡Atención! Los resultados difieren.")

def main():
    print("==================================================")
    print("      PARTE B y C: COMPARATIVA DE ALGORITMOS      ")
    print("==================================================")
    
    # Lista de mapas a evaluar
    mapas_a_evaluar = [
        ("Mapa de Prueba 1", MAPA_1),
        ("Mapa de Prueba 2", MAPA_2)
    ]
    
    for nombre, texto in mapas_a_evaluar:
        ejecutar_comparativa(nombre, texto)
    
    print("\n==================================================")
    print("             FIN DE LA COMPARACIÓN                ")
    print("==================================================")

if __name__ == "__main__":
    main()