#Como ejecutar

#entrar a la ruta \Users\jorge\Desktop\taller IA 2\src>

#para las fases 1 a 5 es: python main.py

#para la opcion B y C de la actividad guiada es: python main2.py

1. ¿Por qué BFS encuentra el camino más corto en grafos sin pesos?
Porque explora el grafo por niveles de forma radial (onda expansiva). Al usar una cola (FIFO), analiza primero todos los nodos a 1 paso de distancia, luego todos los nodos a 2 pasos, y así sucesivamente. En el momento en que toca la meta, se garantiza que no existía ninguna otra ruta con menos aristas o saltos intermedios. Además, cada nodo se visita por primera vez mediante la ruta más corta posible desde el origen, lo que asegura un resultado óptimo en grafos sin pesos.

2. ¿Por qué DFS puede encontrar una ruta más larga?
Porque su naturaleza es explorar a ciegas una sola rama hasta el fondo usando una pila (LIFO). Si la primera opción que elige de forma arbitraria lo lleva hacia la meta dando un gran rodeo, el algoritmo la tomará sin saber que quizás al lado (en otra rama no explorada aún) había un camino directo de un solo paso. Por esta razón, DFS no garantiza encontrar la ruta más corta, sino simplemente una ruta válida hacia el destino.

3. ¿Qué ventaja tiene A* frente a BFS?
La ventaja es la eficiencia y dirección (inteligencia). Mientras BFS se expande en todas las direcciones de forma simétrica (gastando memoria y tiempo procesando nodos inútiles), A* utiliza una heurística para priorizar los nodos que físicamente se acercan más a la meta. Esto reduce drásticamente el espacio de búsqueda.

4. ¿Qué ocurre si la heurística sobreestima el costo real?
Si la heurística sobreestima (es decir, estima un costo mayor al real), el algoritmo pierde la garantía de optimidad. Dejará de ser un A* estricto y se comportará de forma "codiciosa" (Greedy), lo que significa que encontrará un camino mucho más rápido, pero no necesariamente el más corto.

5. ¿Por qué es útil imprimir la frontera durante la depuración?

Imprimir la frontera durante la depuración permite observar paso a paso cómo el algoritmo va explorando los nodos y tomando decisiones. Esto facilita comprobar que la estructura utilizada funciona correctamente, ya sea una cola, una pila o una cola de prioridad, además de ayudar a detectar posibles errores, como bucles infinitos o la evaluación de nodos que no deberían procesarse debido a problemas en el control de vecinos o nodos visitados.

Reflexión final

Durante el desarrollo de este taller fue posible comprender el funcionamiento de los algoritmos BFS, DFS y A*, además de identificar las diferencias entre cada uno. El algoritmo más sencillo de implementar y depurar fue BFS, ya que explora los nodos por niveles y permite seguir su recorrido de forma más clara. En cambio, DFS requirió mayor atención porque avanza primero en profundidad antes de retroceder, lo que hace que el seguimiento del recorrido sea menos intuitivo. Uno de los errores que apareció con mayor frecuencia fue marcar los nodos como visitados demasiado tarde, provocando que algunos se agregaran varias veces a la frontera y aumentando el uso de memoria de forma innecesaria.

Después de corregir ese problema y registrar los nodos como visitados desde el momento en que eran descubiertos, el funcionamiento de los algoritmos fue más eficiente y ordenado. Este taller también permitió entender que la elección del algoritmo depende del tipo de problema que se desea resolver. BFS es adecuado cuando se necesita garantizar el camino más corto en grafos sin pesos, DFS es útil para recorrer completamente una estructura o verificar su conectividad, mientras que A* ofrece un mejor rendimiento en problemas de navegación y búsqueda de rutas, ya que utiliza una heurística que reduce la cantidad de nodos explorados y optimiza el tiempo de búsqueda.