"""
Punto de entrada para el Juego de la Vida.
"""

from .visual import VisualizadorJuegoVida


def main():
    print("=" * 60)
    print("🎮 JUEGO DE LA VIDA DE CONWAY (15×15)")
    print("=" * 60)
    print("\nInstrucciones:")
    print("  • Haz clic en el tablero para activar/desactivar células.")
    print("  • Usa los botones para controlar la simulación.")
    print("  • Selecciona patrones predefinidos en el panel izquierdo.")
    print("  • Ajusta la velocidad con el deslizador.\n")

    visual = VisualizadorJuegoVida(filas=15, columnas=15)
    visual.mostrar()


if __name__ == "__main__":
    main()