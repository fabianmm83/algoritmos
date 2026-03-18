import copy
import random
import time

class CuadroMagico:
    def __init__(self, n=10):
        self.n = n
        self.M = n * (n*n + 1) // 2  # Constante mágica = 505 para n=10
        self.tablero = [[0] * n for _ in range(n)]
        self.numeros_usados = set()
        
    def imprimir(self):
        """Imprime el cuadro en formato legible"""
        print("\n" + "-" * 70)
        for i in range(self.n):
            fila = ""
            for j in range(self.n):
                if self.tablero[i][j] == 0:
                    fila += "    ."
                else:
                    fila += f"{self.tablero[i][j]:5d}"
            print(fila)
        print(f"\nConstante mágica: {self.M}")
        print("-" * 70)
    
    def asignar(self, i, j, valor):
        """Asigna un valor a una celda"""
        if valor != 0 and valor in self.numeros_usados:
            return False
        if self.tablero[i][j] != 0:
            self.numeros_usados.remove(self.tablero[i][j])
        self.tablero[i][j] = valor
        if valor != 0:
            self.numeros_usados.add(valor)
        return True
    
    def verificar_solucion(self):
        """Verifica si el tablero actual es un cuadrado mágico válido"""
        # Verificar que todos los números del 1 al 100 estén presentes
        if len(self.numeros_usados) != self.n * self.n:
            return False
        
        # Verificar filas
        for i in range(self.n):
            suma_fila = sum(self.tablero[i][j] for j in range(self.n))
            if suma_fila != self.M:
                return False
        
        # Verificar columnas
        for j in range(self.n):
            suma_col = sum(self.tablero[i][j] for i in range(self.n))
            if suma_col != self.M:
                return False
        
        # Verificar diagonal principal
        suma_diag1 = sum(self.tablero[i][i] for i in range(self.n))
        if suma_diag1 != self.M:
            return False
        
        # Verificar diagonal secundaria
        suma_diag2 = sum(self.tablero[i][self.n-1-i] for i in range(self.n))
        if suma_diag2 != self.M:
            return False
        
        return True
    
    def sumas_parciales(self):
        """Calcula sumas parciales de filas, columnas y diagonales"""
        suma_filas = [0] * self.n
        suma_columnas = [0] * self.n
        celdas_filas = [0] * self.n
        celdas_columnas = [0] * self.n
        
        for i in range(self.n):
            for j in range(self.n):
                val = self.tablero[i][j]
                if val != 0:
                    suma_filas[i] += val
                    suma_columnas[j] += val
                    celdas_filas[i] += 1
                    celdas_columnas[j] += 1
        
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
            'count_filas': celdas_filas,
            'count_columnas': celdas_columnas,
            'count_diag1': celdas_diag1,
            'count_diag2': celdas_diag2
        }


class ResolvedorCuadroMagico:
    def __init__(self, cuadro):
        self.cuadro = cuadro
        self.n = cuadro.n
        self.M = cuadro.M
        self.llamadas = 0
        self.mejor_progreso = 0
        self.mejor_tablero = None
        self.tiempo_limite = None
        self.inicio = None
        
    def _encontrar_vacia(self):
        """Encuentra la primera celda vacía"""
        for i in range(self.n):
            for j in range(self.n):
                if self.cuadro.tablero[i][j] == 0:
                    return (i, j)
        return None
    
    def _es_valido(self, i, j, valor):
        """Verifica si asignar valor es válido (sin conflictos de unicidad)"""
        if valor in self.cuadro.numeros_usados:
            return False
        
        # Verificar fila
        for k in range(self.n):
            if self.cuadro.tablero[i][k] == valor:
                return False
        
        # Verificar columna
        for k in range(self.n):
            if self.cuadro.tablero[k][j] == valor:
                return False
        
        return True
    
    def _poda_sumas(self, i, j, valor):
        """
        Verifica si es posible alcanzar la constante mágica con esta asignación.
        """
        sumas = self.cuadro.sumas_parciales()
        
        # Nueva suma si asignamos este valor
        nueva_suma_fila = sumas['filas'][i] + valor
        nueva_suma_col = sumas['columnas'][j] + valor
        
        celdas_restantes_fila = self.n - sumas['count_filas'][i] - 1
        celdas_restantes_col = self.n - sumas['count_columnas'][j] - 1
        
        # Verificar fila
        if celdas_restantes_fila == 0:
            if nueva_suma_fila != self.M:
                return False
        else:
            min_posible = nueva_suma_fila + celdas_restantes_fila * 1
            max_posible = nueva_suma_fila + celdas_restantes_fila * (self.n*self.n)
            if min_posible > self.M or max_posible < self.M:
                return False
        
        # Verificar columna
        if celdas_restantes_col == 0:
            if nueva_suma_col != self.M:
                return False
        else:
            min_posible = nueva_suma_col + celdas_restantes_col * 1
            max_posible = nueva_suma_col + celdas_restantes_col * (self.n*self.n)
            if min_posible > self.M or max_posible < self.M:
                return False
        
        # Diagonal principal
        if i == j:
            nueva_diag = sumas['diag1'] + valor
            restantes = self.n - sumas['count_diag1'] - 1
            if restantes == 0:
                if nueva_diag != self.M:
                    return False
            else:
                min_posible = nueva_diag + restantes * 1
                max_posible = nueva_diag + restantes * (self.n*self.n)
                if min_posible > self.M or max_posible < self.M:
                    return False
        
        # Diagonal secundaria
        if i + j == self.n - 1:
            nueva_diag = sumas['diag2'] + valor
            restantes = self.n - sumas['count_diag2'] - 1
            if restantes == 0:
                if nueva_diag != self.M:
                    return False
            else:
                min_posible = nueva_diag + restantes * 1
                max_posible = nueva_diag + restantes * (self.n*self.n)
                if min_posible > self.M or max_posible < self.M:
                    return False
        
        return True
    
    def _backtrack(self, profundidad=0):
        """Backtracking con podas y verificación final"""
        # Verificar tiempo límite si está definido
        if self.tiempo_limite and time.time() - self.inicio > self.tiempo_limite:
            return False
            
        self.llamadas += 1
        
        # Mostrar progreso
        if self.llamadas % 1000 == 0:
            asignadas = sum(1 for i in range(self.n) for j in range(self.n) 
                           if self.cuadro.tablero[i][j] != 0)
            print(f"  Progreso: {self.llamadas} llamadas, {asignadas}/100 celdas, prof {profundidad}")
            
            if asignadas > self.mejor_progreso:
                self.mejor_progreso = asignadas
                self.mejor_tablero = copy.deepcopy(self.cuadro.tablero)
                print(f"  🎯 NUEVO RÉCORD: {asignadas} celdas!")
        
        # Encontrar celda vacía
        var = self._encontrar_vacia()
        if var is None:
            # No hay más celdas vacías, verificar si es solución válida
            if self.cuadro.verificar_solucion():
                return True
            return False
        
        i, j = var
        
        # Probar números en orden aleatorio
        numeros = list(range(1, self.n*self.n + 1))
        # Quitar los ya usados
        numeros = [n for n in numeros if n not in self.cuadro.numeros_usados]
        random.shuffle(numeros)
        
        for valor in numeros:
            # Verificar validez básica
            if not self._es_valido(i, j, valor):
                continue
            
            # Poda por sumas
            if not self._poda_sumas(i, j, valor):
                continue
            
            # Asignar
            self.cuadro.asignar(i, j, valor)
            
            # Recursión
            if self._backtrack(profundidad + 1):
                return True
            
            # Desasignar
            self.cuadro.asignar(i, j, 0)
        
        return False
    
    def resolver(self, tiempo_limite=None):
        """Intenta resolver el cuadro mágico con límite de tiempo opcional"""
        self.tiempo_limite = tiempo_limite
        self.inicio = time.time()
        
        print(f"\n{'='*70}")
        print(f"🎯 RESOLVIENDO CUADRO MÁGICO {self.n}×{self.n}")
        print(f"{'='*70}")
        print(f"Constante mágica: {self.M}")
        print(f"Números: 1 al {self.n*self.n}")
        if tiempo_limite:
            print(f"Límite de tiempo: {tiempo_limite} segundos")
        print(f"{'='*70}\n")
        
        self.llamadas = 0
        self.mejor_progreso = 0
        
        exito = self._backtrack()
        
        tiempo = time.time() - self.inicio
        
        print(f"\n{'='*70}")
        print("📊 RESULTADOS FINALES")
        print(f"{'='*70}")
        
        if exito:
            print(f"\n✅ ¡SOLUCIÓN VÁLIDA ENCONTRADA en {tiempo:.2f} segundos!")
            print("\nVerificando...")
            if self.cuadro.verificar_solucion():
                print("✅ TODAS LAS SUMAS SON CORRECTAS")
                self.cuadro.imprimir()
            else:
                print("❌ ERROR: La solución no es válida")
            return True
        else:
            print(f"\n❌ No se encontró solución después de {tiempo:.2f} segundos")
            print(f"Llamadas realizadas: {self.llamadas}")
            print(f"Mejor progreso: {self.mejor_progreso}/100 celdas")
            
            if self.mejor_tablero:
                print("\n📊 Mejor configuración encontrada:")
                cuadro_temp = CuadroMagico(self.n)
                cuadro_temp.tablero = self.mejor_tablero
                cuadro_temp.imprimir()
                print("\n(Nota: esta configuración parcial no es una solución válida)")
            
            return False