"""
Módulo con la lógica del Juego de la Vida de Conway.
"""

class JuegoVida:
    def __init__(self, filas=15, columnas=15):
        self.filas = filas
        self.columnas = columnas
        self.tablero = [[0] * columnas for _ in range(filas)]
        self.generacion = 0

    def inicializar_aleatorio(self, prob_viva=0.3):
        """Inicializa el tablero con células vivas aleatoriamente."""
        import random
        for i in range(self.filas):
            for j in range(self.columnas):
                self.tablero[i][j] = 1 if random.random() < prob_viva else 0
        self.generacion = 0

    def inicializar_glider(self):
        """Inicializa un planeador (glider) clásico."""
        self.tablero = [[0] * self.columnas for _ in range(self.filas)]
        # Patrón del planeador (3x3)
        glider = [(0, 1), (1, 2), (2, 0), (2, 1), (2, 2)]
        for i, j in glider:
            if i < self.filas and j < self.columnas:
                self.tablero[i][j] = 1
        self.generacion = 0

    def inicializar_bloque(self):
        """Inicializa un bloque estable (2x2)."""
        self.tablero = [[0] * self.columnas for _ in range(self.filas)]
        bloque = [(0, 0), (0, 1), (1, 0), (1, 1)]
        for i, j in bloque:
            if i < self.filas and j < self.columnas:
                self.tablero[i][j] = 1
        self.generacion = 0

    def inicializar_oscilador(self):
        """Inicializa un oscilador (blinker)."""
        self.tablero = [[0] * self.columnas for _ in range(self.filas)]
        # Blinker horizontal en el centro
        centro_i, centro_j = self.filas // 2, self.columnas // 2
        for j in range(centro_j - 1, centro_j + 2):
            if 0 <= centro_i < self.filas and 0 <= j < self.columnas:
                self.tablero[centro_i][j] = 1
        self.generacion = 0

    def contar_vecinos_vivos(self, i, j):
        """Cuenta los vecinos vivos en las 8 posiciones alrededor de (i,j)."""
        vecinos = 0
        for di in [-1, 0, 1]:
            for dj in [-1, 0, 1]:
                if di == 0 and dj == 0:
                    continue
                ni, nj = i + di, j + dj
                if 0 <= ni < self.filas and 0 <= nj < self.columnas:
                    vecinos += self.tablero[ni][nj]
        return vecinos

    def siguiente_generacion(self):
        """Calcula y aplica la siguiente generación."""
        nuevo_tablero = [[0] * self.columnas for _ in range(self.filas)]
        for i in range(self.filas):
            for j in range(self.columnas):
                vecinos = self.contar_vecinos_vivos(i, j)
                if self.tablero[i][j] == 1:
                    # Regla de supervivencia
                    if vecinos in (2, 3):
                        nuevo_tablero[i][j] = 1
                else:
                    # Regla de nacimiento
                    if vecinos == 3:
                        nuevo_tablero[i][j] = 1
        self.tablero = nuevo_tablero
        self.generacion += 1
        return self.tablero

    def limpiar(self):
        """Limpia el tablero (todas las células muertas)."""
        self.tablero = [[0] * self.columnas for _ in range(self.filas)]
        self.generacion = 0

    def alternar_celula(self, i, j):
        """Cambia el estado de una célula (útil para edición manual)."""
        if 0 <= i < self.filas and 0 <= j < self.columnas:
            self.tablero[i][j] = 1 - self.tablero[i][j]