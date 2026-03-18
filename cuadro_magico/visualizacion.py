import matplotlib.pyplot as plt
import numpy as np

def dibujar_cuadro(cuadro, titulo="Cuadro Mágico"):
    """Visualiza el cuadro mágico como heatmap"""
    fig, ax = plt.subplots(1, 1, figsize=(10, 8))
    
    # Crear matriz para visualización
    matriz = np.array([[cuadro.obtener_valor(i, j) for j in range(cuadro.n)] 
                       for i in range(cuadro.n)])
    
    # Heatmap
    im = ax.imshow(matriz, cmap='viridis', interpolation='nearest')
    
    # Añadir números
    for i in range(cuadro.n):
        for j in range(cuadro.n):
            val = matriz[i, j]
            if val != 0:
                color = 'white' if val > 50 else 'black'
                ax.text(j, i, str(val), ha='center', va='center', color=color, fontsize=8)
            else:
                ax.text(j, i, '.', ha='center', va='center', color='gray', fontsize=8)
    
    ax.set_xticks(range(cuadro.n))
    ax.set_yticks(range(cuadro.n))
    ax.set_title(f"{titulo}\nConstante mágica: {cuadro.M}")
    plt.colorbar(im, ax=ax, label='Valor')
    plt.tight_layout()
    plt.show()

def graficar_progreso(historico):
    """Grafica la evolución del progreso"""
    plt.figure(figsize=(10, 5))
    llamadas = [h[0] for h in historico]
    celdas = [h[1] for h in historico]
    
    plt.plot(llamadas, celdas, 'b-', linewidth=2)
    plt.xlabel('Llamadas recursivas')
    plt.ylabel('Celdas completadas')
    plt.title('Progreso de la búsqueda')
    plt.grid(True, alpha=0.3)
    plt.show()