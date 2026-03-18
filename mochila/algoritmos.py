import random
import math
from typing import List, Tuple
from .modelo import Mochila

class SimulatedAnnealing:
    def __init__(self, 
                 mochila: Mochila,
                 temp_inicial: float = 100.0,
                 temp_final: float = 0.01,
                 alpha: float = 0.95,
                 iteraciones_por_temp: int = 100):
        
        self.mochila = mochila
        self.temp_inicial = temp_inicial
        self.temp_final = temp_final
        self.alpha = alpha
        self.iteraciones_por_temp = iteraciones_por_temp
        
    def generar_vecino(self, solucion: List[int]) -> List[int]:
        """Genera un vecino cambiando un bit aleatorio"""
        vecino = solucion.copy()
        i = random.randint(0, len(solucion) - 1)
        vecino[i] = 1 - vecino[i]  # Flip: 0→1 o 1→0
        return vecino
    
    def probabilidad_aceptacion(self, delta: float, temperatura: float) -> float:
        """Probabilidad de aceptar una solución peor"""
        if delta >= 0:
            return 1.0
        return math.exp(delta / temperatura)
    
    def buscar(self, verbose: bool = True) -> Tuple[List[int], int, float, List[float]]:
        """
        Ejecuta simulated annealing.
        Retorna: (mejor_solucion, iteraciones, mejor_valor, historial)
        """
        n = self.mochila.n
        
        # Solución inicial aleatoria
        solucion_actual = [random.randint(0, 1) for _ in range(n)]
        valor_actual = self.mochila.funcion_objetivo(solucion_actual)
        
        mejor_solucion = solucion_actual.copy()
        mejor_valor = valor_actual
        
        temperatura = self.temp_inicial
        iteracion = 0
        historial = [mejor_valor]
        
        while temperatura > self.temp_final:
            for _ in range(self.iteraciones_por_temp):
                iteracion += 1
                
                # Generar vecino
                vecino = self.generar_vecino(solucion_actual)
                valor_vecino = self.mochila.funcion_objetivo(vecino)
                
                # Calcular delta (para maximización)
                delta = valor_vecino - valor_actual
                
                # Decidir si aceptar
                if delta > 0 or random.random() < self.probabilidad_aceptacion(delta, temperatura):
                    solucion_actual = vecino
                    valor_actual = valor_vecino
                    
                    # Actualizar mejor solución
                    if valor_actual > mejor_valor:
                        mejor_solucion = solucion_actual.copy()
                        mejor_valor = valor_actual
                        historial.append(mejor_valor)
                        
                        if verbose:
                            print(f"Iter {iteracion}: Nuevo mejor valor = {mejor_valor}")
            
            temperatura *= self.alpha
            
            if verbose and iteracion % 500 == 0:
                print(f"Temp: {temperatura:.2f}, Mejor: {mejor_valor}")
        
        return mejor_solucion, iteracion, mejor_valor, historial

class HillClimbing:
    """Hill Climbing básico para comparación"""
    
    def __init__(self, mochila: Mochila):
        self.mochila = mochila
    
    def generar_todos_vecinos(self, solucion: List[int]) -> List[List[int]]:
        """Genera todos los vecinos (cambiar un bit)"""
        vecinos = []
        for i in range(len(solucion)):
            vecino = solucion.copy()
            vecino[i] = 1 - vecino[i]
            vecinos.append(vecino)
        return vecinos
    
    def buscar(self, max_iter: int = 1000) -> Tuple[List[int], int, float]:
        """Hill climbing con reinicios aleatorios"""
        n = self.mochila.n
        
        mejor_global = None
        mejor_valor_global = -1
        iteraciones_totales = 0
        
        for reinicio in range(10):  # 10 reinicios
            # Solución inicial aleatoria
            solucion_actual = [random.randint(0, 1) for _ in range(n)]
            valor_actual = self.mochila.funcion_objetivo(solucion_actual)
            
            mejoro = True
            iteraciones = 0
            
            while mejoro and iteraciones < max_iter:
                mejoro = False
                vecinos = self.generar_todos_vecinos(solucion_actual)
                
                # Evaluar todos los vecinos
                mejor_vecino = None
                mejor_valor_vecino = valor_actual
                
                for vecino in vecinos:
                    iteraciones += 1
                    iteraciones_totales += 1
                    valor_vecino = self.mochila.funcion_objetivo(vecino)
                    
                    if valor_vecino > mejor_valor_vecino:
                        mejor_valor_vecino = valor_vecino
                        mejor_vecino = vecino
                        mejoro = True
                
                if mejoro:
                    solucion_actual = mejor_vecino
                    valor_actual = mejor_valor_vecino
            
            # Actualizar mejor global
            if valor_actual > mejor_valor_global:
                mejor_valor_global = valor_actual
                mejor_global = solucion_actual.copy()
        
        return mejor_global, iteraciones_totales, mejor_valor_global
    
    
    