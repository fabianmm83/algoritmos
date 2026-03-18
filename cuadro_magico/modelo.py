class CuadroMagico:
    def __init__(self, n=10):
        self.n = n
        self.M = n * (n*n + 1) // 2  # Constante mágica = 505 para n=10
        self.tablero = [[0] * n for _ in range(n)]
        self.fijo = [[False] * n for _ in range(n)]
        self.numeros_usados = set()
        
    def imprimir(self):
        """Imprime el cuadro en formato legible"""
        for i in range(self.n):
            fila = ""
            for j in range(self.n):
                if self.tablero[i][j] == 0:
                    fila += "    ."
                else:
                    fila += f"{self.tablero[i][j]:5d}"
            print(fila)
        print(f"\nConstante mágica: {self.M}")
    
    def obtener_valor(self, i, j):
        return self.tablero[i][j]
    
    def es_fijo(self, i, j):
        return self.fijo[i][j]
    
    def asignar(self, i, j, valor):
        if valor != 0 and valor in self.numeros_usados:
            return False
        if self.tablero[i][j] != 0:
            self.numeros_usados.remove(self.tablero[i][j])
        self.tablero[i][j] = valor
        if valor != 0:
            self.numeros_usados.add(valor)
        return True
    
    def sumas_parciales(self):
        """Calcula sumas parciales de filas, columnas y diagonales"""
        suma_filas = [0] * self.n
        suma_columnas = [0] * self.n
        celdas_por_fila = [0] * self.n
        celdas_por_columna = [0] * self.n
        
        for i in range(self.n):
            for j in range(self.n):
                val = self.tablero[i][j]
                if val != 0:
                    suma_filas[i] += val
                    suma_columnas[j] += val
                    celdas_por_fila[i] += 1
                    celdas_por_columna[j] += 1
        
        # Diagonales
        suma_diag1 = 0
        suma_diag2 = 0
        celdas_diag1 = 0
        celdas_diag2 = 0
        
        for i in range(self.n):
            if self.tablero[i][i] != 0:
                suma_diag1 += self.tablero[i][i]
                celdas_diag1 += 1
            if self.tablero[i][self.n-1-i] != 0:
                suma_diag2 += self.tablero[i][self.n-1-i]
                celdas_diag2 += 1
        
        return {
            'filas': suma_filas,
            'columnas': suma_columnas,
            'diag1': suma_diag1,
            'diag2': suma_diag2,
            'count_filas': celdas_por_fila,
            'count_columnas': celdas_por_columna,
            'count_diag1': celdas_diag1,
            'count_diag2': celdas_diag2
        }