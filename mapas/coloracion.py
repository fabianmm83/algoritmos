def es_bipartito(grafo):
    """Verifica si el grafo es bipartito y devuelve (True, colores) o (False, None)"""
    colores = {}
    for nodo in grafo.lista_nodos():
        if nodo not in colores:
            colores[nodo] = 0
            pila = [nodo]
            while pila:
                u = pila.pop()
                for v in grafo.vecinos(u):
                    if v not in colores:
                        colores[v] = 1 - colores[u]
                        pila.append(v)
                    elif colores[v] == colores[u]:
                        return False, None
    return True, colores


def dsatur(grafo):
    """
    Algoritmo DSATUR para coloreo de grafos.
    Retorna (diccionario de colores, número de colores usado)
    """
    colores = {}
    grados_saturacion = {nodo: 0 for nodo in grafo.lista_nodos()}
    grados = {nodo: len(grafo.vecinos(nodo)) for nodo in grafo.lista_nodos()}

    # Seleccionar el nodo de mayor grado inicial
    nodo_inicial = max(grados, key=grados.get)
    colores[nodo_inicial] = 0
    for v in grafo.vecinos(nodo_inicial):
        grados_saturacion[v] = 1  # porque ya tiene un vecino coloreado

    while len(colores) < grafo.numero_nodos():
        # Nodos no coloreados
        candidatos = [n for n in grafo.lista_nodos() if n not in colores]
        # Ordenar por saturación descendente, luego por grado
        candidatos.sort(key=lambda n: (grados_saturacion[n], grados[n]), reverse=True)
        nodo = candidatos[0]

        # Colores de los vecinos ya coloreados
        colores_vecinos = {colores[v] for v in grafo.vecinos(nodo) if v in colores}
        color = 0
        while color in colores_vecinos:
            color += 1
        colores[nodo] = color

        # Actualizar saturación de vecinos no coloreados
        for v in grafo.vecinos(nodo):
            if v not in colores:
                # Recalcular saturación: número de colores distintos entre vecinos coloreados
                colores_distintos = {colores[u] for u in grafo.vecinos(v) if u in colores}
                grados_saturacion[v] = len(colores_distintos)

    num_colores = max(colores.values()) + 1
    return colores, num_colores


def backtracking_min_colores(grafo, max_colores=None):
    """
    Backtracking para encontrar el mínimo número de colores (para grafos pequeños).
    Retorna (colores, num_colores) o (None, max_colores) si no encuentra.
    """
    nodos = grafo.lista_nodos()
    n = len(nodos)
    if max_colores is None:
        max_colores = n  # cota superior trivial

    # Ordenar por grado descendente para mejorar poda
    grados = {nodo: len(grafo.vecinos(nodo)) for nodo in nodos}
    nodos_ordenados = sorted(nodos, key=lambda x: grados[x], reverse=True)
    indice = {nodo: i for i, nodo in enumerate(nodos_ordenados)}

    # Precalcular vecinos en índices
    vecinos_indices = {i: [indice[v] for v in grafo.vecinos(nodos_ordenados[i])] for i in range(n)}
    colores_asignados = [-1] * n

    def es_valido(i, c):
        for v in vecinos_indices[i]:
            if colores_asignados[v] == c:
                return False
        return True

    def backtrack(i, num_colores):
        if i == n:
            return True
        for c in range(num_colores):
            if es_valido(i, c):
                colores_asignados[i] = c
                if backtrack(i + 1, num_colores):
                    return True
                colores_asignados[i] = -1
        return False

    for num_colores in range(1, max_colores + 1):
        colores_asignados = [-1] * n
        if backtrack(0, num_colores):
            resultado = {nodos_ordenados[i]: colores_asignados[i] for i in range(n)}
            return resultado, num_colores
    return None, max_colores