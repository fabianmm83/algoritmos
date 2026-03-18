class Grafo:
    def __init__(self):
        self.adyacencias = {}
        self.nodos = []

    def agregar_nodo(self, nodo):
        if nodo not in self.adyacencias:
            self.adyacencias[nodo] = set()
            self.nodos.append(nodo)

    def agregar_arista(self, u, v):
        self.agregar_nodo(u)
        self.agregar_nodo(v)
        self.adyacencias[u].add(v)
        self.adyacencias[v].add(u)

    def vecinos(self, nodo):
        return self.adyacencias.get(nodo, set())

    def numero_nodos(self):
        return len(self.nodos)

    def lista_nodos(self):
        return self.nodos


def leer_adyacencias(archivo):
    """Lee un archivo de adyacencias en formato 'NODO: lista'"""
    grafo = Grafo()
    with open(archivo, 'r', encoding='utf-8') as f:
        for linea in f:
            linea = linea.strip()
            if not linea or linea.startswith('#'):
                continue
            if ':' in linea:
                nodo, ady = linea.split(':')
                nodo = nodo.strip()
                ady = ady.strip()
                if ady:
                    vecinos = [v.strip() for v in ady.split(',')]
                    for v in vecinos:
                        grafo.agregar_arista(nodo, v)
                else:
                    grafo.agregar_nodo(nodo)
    return grafo