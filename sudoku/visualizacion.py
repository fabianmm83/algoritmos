import matplotlib.pyplot as plt
import matplotlib.patches as patches

def dibujar_sudoku(sudoku, titulo="Sudoku"):
    """Dibuja el tablero de Sudoku usando matplotlib"""
    fig, ax = plt.subplots(1, 1, figsize=(8, 8))
    ax.set_xlim(0, sudoku.tamaño)
    ax.set_ylim(0, sudoku.tamaño)
    ax.set_aspect('equal')
    
    # Dibujar líneas de la cuadrícula
    for i in range(sudoku.tamaño + 1):
        lw = 3 if i % sudoku.sub_tamaño == 0 else 1
        ax.axhline(i, color='black', linewidth=lw)
        ax.axvline(i, color='black', linewidth=lw)
    
    # Dibujar números
    for i in range(sudoku.tamaño):
        for j in range(sudoku.tamaño):
            val = sudoku.obtener_valor(i, j)
            if val != 0:
                if sudoku.tamaño == 9:
                    texto = str(val)
                else:
                    if val < 10:
                        texto = str(val)
                    else:
                        texto = chr(ord('A') + val - 10)
                # Color rojo para celdas fijas, azul para resueltas
                color = 'red' if sudoku.es_fijo(i, j) else 'blue'
                ax.text(j + 0.5, sudoku.tamaño - i - 0.5, texto,
                        ha='center', va='center', fontsize=16, color=color)
    
    ax.set_xticks([])
    ax.set_yticks([])
    ax.set_title(titulo)
    plt.tight_layout()
    plt.show()