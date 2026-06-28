"""
Archivo principal de ejecución.
Estructurado para utilizar los módulos graph_search.py y grid_search.py.
"""

from graph_search import bfs, dfs
from grid_search import (
    load_grid_from_text, 
    find_symbol, 
    neighbors, 
    astar_grid, 
    render_grid_with_path,
    bfs_grid # Incluimos la función de grid para fase 4
)

grafo = {
    "A": ["B", "C"], "B": ["D", "E"], "C": ["F"], "D": [], "E": ["F"], "F": []
}

mapas_prueba = [
    """S....
.##..
...#.
.#..G""",
    """S.###
.....
#.##.
#...G"""
]

def fase_1_representar_grafo():
    print("\n=== FASE 1: REPRESENTAR UN GRAFO SIMPLE ===")
    for nodo, vecinos in grafo.items():
        print(f"  Nodo {nodo} conectado con -> {vecinos}")

def fase_2_bfs_incremental():
    print("\n=== FASE 2: IMPLEMENTAR BFS DE FORMA INCREMENTAL ===")
    camino = bfs(grafo, start="A", goal="F", debug=True)
    print(f"-> Resultado final BFS: {camino}")

def fase_3_dfs_incremental():
    print("\n=== FASE 3: IMPLEMENTAR DFS DE FORMA INCREMENTAL ===")
    camino = dfs(grafo, start="A", goal="F", debug=True)
    print(f"-> Resultado final DFS: {camino}")

def fase_4_mapas_cuadricula():
    print("\n=== FASE 4: TRABAJAR CON MAPAS DE CUADRÍCULA ===")
    for i, mapa in enumerate(mapas_prueba):
        print(f"\n--- Probando Mapa {i+1} ---")
        cuadricula = load_grid_from_text(mapa)
        inicio = find_symbol(cuadricula, "S")
        print(f"   Inicio 'S' en: {inicio}")
        print(f"   Vecinos transitables: {list(neighbors(cuadricula, inicio))}")
        # Proceso visual BFS
        camino_bfs = bfs_grid(cuadricula, debug=True)
        print(f"   Camino BFS: {camino_bfs}")

def fase_5_implementar_astar():
    print("\n=== FASE 5: IMPLEMENTAR A* EN CUADRÍCULA ===")
    for i, mapa in enumerate(mapas_prueba):
        print(f"\n--- Ejecutando A* en Mapa {i+1} ---")
        cuadricula = load_grid_from_text(mapa)
        camino_astar = astar_grid(cuadricula, debug=True)
        print(f"   Camino encontrado: {camino_astar}")
        print("   Visualización:")
        print(render_grid_with_path(cuadricula, camino_astar))

if __name__ == "__main__":
    fase_1_representar_grafo()
    fase_2_bfs_incremental()
    fase_3_dfs_incremental()
    fase_4_mapas_cuadricula()
    fase_5_implementar_astar()