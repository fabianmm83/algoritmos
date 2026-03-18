import matplotlib.pyplot as plt
import networkx as nx
from matplotlib.patches import Rectangle
from collections import Counter


def dibujar_grafo(grafo, colores=None, titulo="Coloreo de mapa"):
    """Dibuja el grafo con colores (si se proporcionan)"""
    G = nx.Graph()
    for nodo in grafo.lista_nodos():
        G.add_node(nodo)
    for u in grafo.lista_nodos():
        for v in grafo.vecinos(u):
            if u < v:  # evitar duplicados
                G.add_edge(u, v)

    pos = nx.spring_layout(G, seed=42)
    plt.figure(figsize=(8, 6))

    if colores:
        color_map = [colores[nodo] for nodo in G.nodes()]
        nx.draw(G, pos, with_labels=True, node_color=color_map, cmap=plt.cm.tab10,
                node_size=500, font_size=10, font_color='white')
    else:
        nx.draw(G, pos, with_labels=True, node_color='lightblue', node_size=500)

    plt.title(titulo)
    plt.axis('off')
    plt.tight_layout()
    plt.show()


def dibujar_histograma_colores(colores, titulo="Distribución de colores"):
    """Muestra un histograma de los colores asignados"""
    conteo = Counter(colores.values())
    colores_ordenados = sorted(conteo.keys())
    frecuencias = [conteo[c] for c in colores_ordenados]

    plt.figure(figsize=(10, 5))
    plt.bar(colores_ordenados, frecuencias, color=[plt.cm.tab10(c) for c in colores_ordenados])
    plt.xlabel('Color')
    plt.ylabel('Número de países')
    plt.title(titulo)
    plt.xticks(colores_ordenados)
    for i, (c, f) in enumerate(zip(colores_ordenados, frecuencias)):
        plt.text(c, f + 0.5, str(f), ha='center')
    plt.show()


def dibujar_tabla_colores(colores):
    """
    Para 100 países con nombres P001...P100, dibuja una cuadrícula 10x10 con los colores.
    """
    # Ordenar nodos por número
    nodos = sorted(colores.keys(), key=lambda x: int(x[1:]) if x[1:].isdigit() else x)
    if len(nodos) != 100:
        dibujar_histograma_colores(colores)
        return

    matriz = [[0] * 10 for _ in range(10)]
    for nodo in nodos:
        num = int(nodo[1:]) - 1  # 0 a 99
        fila = num // 10
        col = num % 10
        matriz[fila][col] = colores[nodo]

    fig, ax = plt.subplots(figsize=(8, 8))
    cmap = plt.cm.tab10
    norm = plt.Normalize(vmin=0, vmax=max(colores.values()))

    for i in range(10):
        for j in range(10):
            color_val = matriz[i][j]
            color = cmap(norm(color_val))
            rect = Rectangle((j, 9 - i), 1, 1, facecolor=color, edgecolor='black')
            ax.add_patch(rect)
            ax.text(j + 0.5, 9 - i + 0.5, str(color_val), ha='center', va='center', fontsize=8)

    ax.set_xlim(0, 10)
    ax.set_ylim(0, 10)
    ax.set_xticks(range(10))
    ax.set_yticks(range(10))
    ax.set_xticklabels([str(i + 1) for i in range(10)])
    ax.set_yticklabels([str(10 - i) for i in range(10)])
    ax.set_xlabel('Columna')
    ax.set_ylabel('Fila')
    ax.set_title('Distribución de colores en la cuadrícula 10×10')
    ax.grid(False)
    plt.show()