class Sudoku:
    """Representa un tablero de Sudoku (9x9 o 16x16)"""
    
    def __init__(self, tamaño=9):
        self.tamaño = tamaño
        self.sub_tamaño = 3 if tamaño == 9 else 4
        self.tablero = [[0] * tamaño for _ in range(tamaño)]  # 0 representa vacío
        self.fijo = [[False] * tamaño for _ in range(tamaño)]  # celdas prefijadas
        
    def cargar_desde_texto(self, texto):
        """
        Carga el tablero desde una cadena de texto.
        Para 9x9 espera números del 0 al 9 (0 o . para vacío).
        Para 16x16 espera números 0-9 y letras A-F, y . para vacío.
        """
        lineas = texto.strip().split('\n')
        fila_idx = 0
        
        for linea in lineas:
            if fila_idx >= self.tamaño:
                break
                
            linea = linea.strip()
            if not linea:
                continue
                
            # Dividir por espacios
            partes = [p for p in linea.split() if p]
            
            if len(partes) != self.tamaño:
                print(f"  ⚠️ Línea {fila_idx+1} ignorada: tiene {len(partes)} elementos (esperaba {self.tamaño})")
                continue
                
            # Procesar la fila
            for j, val in enumerate(partes):
                if val == '.':
                    continue
                    
                if self.tamaño == 9:
                    if val.isdigit():
                        self.tablero[fila_idx][j] = int(val)
                        self.fijo[fila_idx][j] = True
                else:  # 16x16
                    if val.isdigit():
                        self.tablero[fila_idx][j] = int(val)
                    else:
                        # Convertir letra A-F a número 10-15
                        letra = val.upper()
                        if 'A' <= letra <= 'F':
                            self.tablero[fila_idx][j] = 10 + ord(letra) - ord('A')
                        else:
                            print(f"  ⚠️ Valor inválido '{val}' en fila {fila_idx+1}, columna {j+1}")
                            continue
                    self.fijo[fila_idx][j] = True
                    
            fila_idx += 1
        
        if fila_idx < self.tamaño:
            print(f"⚠️ Advertencia: solo se cargaron {fila_idx} filas de {self.tamaño}")
    
    def imprimir(self):
        """Imprime el tablero en formato legible"""
        for i in range(self.tamaño):
            fila = ""
            for j in range(self.tamaño):
                if self.tablero[i][j] == 0:
                    fila += ". "
                elif self.tamaño == 9:
                    fila += str(self.tablero[i][j]) + " "
                else:
                    val = self.tablero[i][j]
                    if val < 10:
                        fila += str(val) + " "
                    else:
                        fila += chr(ord('A') + val - 10) + " "
            print(fila)
            
    def obtener_valor(self, i, j):
        return self.tablero[i][j]
    
    def es_fijo(self, i, j):
        return self.fijo[i][j]
    
    def asignar(self, i, j, valor):
        self.tablero[i][j] = valor