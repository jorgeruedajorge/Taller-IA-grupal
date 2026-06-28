#Como ejecutar

#entrar a la ruta \Users\jorge\Desktop\taller IA 2\src>

#para las fases 1 a 5 es: python main.py

#para la opcion B y C de la actividad guiada es: python main2.py

1. ¿Por qué BFS encuentra el camino más corto en grafos sin pesos?
Porque explora el grafo por niveles de forma radial (onda expansiva). Al usar una cola (FIFO), analiza primero todos los nodos a 1 paso de distancia, luego todos los nodos a 2 pasos, y así sucesivamente. En el momento en que toca la meta, se garantiza que no existía ninguna otra ruta con menos aristas o saltos intermedios.

2. ¿Por qué DFS puede encontrar una ruta más larga?
Porque su naturaleza es explorar a ciegas una sola rama hasta el fondo usando una pila (LIFO). Si la primera opción que elige de forma arbitraria lo lleva hacia la meta dando un gran rodeo, el algoritmo la tomará sin saber que quizás al lado (en otra rama no explorada aún) había un camino directo de un solo paso.

3. ¿Qué ventaja tiene A* frente a BFS?
La ventaja es la eficiencia y dirección (inteligencia). Mientras BFS se expande en todas las direcciones de forma simétrica (gastando memoria y tiempo procesando nodos inútiles), A* utiliza una heurística para priorizar los nodos que físicamente se acercan más a la meta. Esto reduce drásticamente el espacio de búsqueda.

4. ¿Qué ocurre si la heurística sobreestima el costo real?
Si la heurística sobreestima (es decir, estima un costo mayor al real), el algoritmo pierde la garantía de optimidad. Dejará de ser un A* estricto y se comportará de forma "codiciosa" (Greedy), lo que significa que encontrará un camino mucho más rápido, pero no necesariamente el más corto.

5. ¿Por qué es útil imprimir la frontera durante la depuración?
Porque te permite ver la "mente" del algoritmo en tiempo real. Imprimir la frontera te ayuda a confirmar:

Si la estructura mecánica es correcta (si se comporta como cola, pila o cola de prioridad).

Si el algoritmo se quedó atrapado en un bucle infinito.

Si está evaluando nodos que no debería debido a un mal filtrado de vecinos o visitados.

REFLEXIÓN FINAL

Durante el desarrollo de este taller, el algoritmo más fácil de depurar fue BFS, debido a que su expansión radial por niveles resulta muy intuitiva de rastrear visualmente en la consola. Por el contrario, la pila en DFS generaba saltos abruptos de profundidad que requerían mayor atención para validar la traza de retroceso. El error que apareció con mayor frecuencia en el equipo fue el marcar los nodos como visitados demasiado tarde. Inicialmente, colocábamos el registro de visitados al extraer el nodo de la frontera; esto causaba que casillas vecinas redundantes se duplicaran en la cola de prioridad de A* o en la cola de BFS, incrementando el uso de memoria de manera innecesaria. Al corregirlo y registrar el nodo inmediatamente al ser descubierto, el flujo se optimizó drásticamente. En el ámbito profesional, elegiríamos BFS exclusivamente cuando se requiera garantizar de forma estricta el camino más corto en un entorno sin pesos ni costos variables. Usaríamos DFS en escenarios de exploración exhaustiva donde la memoria sea muy limitada o interese validar la conectividad total de un laberinto sin importar la longitud de la ruta. Finalmente, A* sería nuestra opción absoluta para videojuegos o mapas reales de navegación ortogonal, ya que su heurística Manhattan evita procesar caminos inútiles, logrando una eficiencia computacional óptima.