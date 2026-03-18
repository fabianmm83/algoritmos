#!/usr/bin/env python3
"""
Versión optimizada del problema de la mochila
Ejecutar con: python run_mochila_optimizado.py
"""

import sys
import os
import random
import time
from typing import List

sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from mochila.utils import crear_mochila
from mochila.algoritmos import SimulatedAnnealing

class SimulatedAnnealingOptimizado(SimulatedAnnealing):
    """Versión mejorada con vecindad inteligente"""
    
    def generar_vecino_inteligente(self, solucion: List[int]) -> List[int]:
        """Genera vecinos de forma más inteligente"""
        vecino = solucion.copy()
        n = len(solucion)
        
        # 70% de las veces: intercambio (quitar uno pesado, poner uno liviano)
        if random.random() < 0.7:
            # Encontrar objetos incluidos y no incluidos
            incluidos = [i for i, v in enumerate(solucion) if v == 1]
            no_incluidos = [i for i, v in enumerate(solucion) if v == 0]
            
            if incluidos and no_incluidos:
                # Quitar uno aleatorio
                quitar = random.choice(incluidos)
                vecino[quitar] = 0
                
                # Poner uno aleatorio de los no incluidos
                poner = random.choice(no_incluidos)
                vecino[poner] = 1
            else:
                # Si no hay mezcla, hacer flip simple
                i = random.randint(0, n - 1)
                vecino[i] = 1 - vecino[i]
        else:
            # 30% de las veces: flip simple
            i = random.randint(0, n - 1)
            vecino[i] = 1 - vecino[i]
        
        return vecino
    
    def buscar(self, verbose: bool = True) -> tuple[List[int], int, float, List[float]]:
        """Versión modificada que usa vecindad inteligente"""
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
                
                # Generar vecino usando método inteligente
                vecino = self.generar_vecino_inteligente(solucion_actual)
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
    
    def buscar_con_reinicios(self, num_reinicios: int = 3, verbose: bool = True):
        """Ejecuta SA con múltiples reinicios"""
        mejor_global = None
        mejor_valor_global = -1
        iteraciones_totales = 0
        historial_global = []
        
        for reinicio in range(num_reinicios):
            if verbose:
                print(f"\n--- Reinicio {reinicio + 1}/{num_reinicios} ---")
            
            # Parámetros más agresivos para reinicios
            temp_inicial = self.temp_inicial
            if reinicio > 0:
                temp_inicial = self.temp_inicial * 0.8  # Reducir temperatura en reinicios
            
            self.temp_inicial = temp_inicial
            
            solucion, iteraciones, valor, historial = self.buscar(verbose=False)
            iteraciones_totales += iteraciones
            
            if valor > mejor_valor_global:
                mejor_valor_global = valor
                mejor_global = solucion
                historial_global = historial
                
                if verbose:
                    print(f"¡Nuevo mejor! Valor: {valor}")
        
        return mejor_global, iteraciones_totales, mejor_valor_global, historial_global

def resolver_con_parametros_optimos():
    """Resuelve ambas mochilas con parámetros optimizados"""
    
    print("="*60)
    print("MOCHILA 0/1 - VERSIÓN OPTIMIZADA")
    print("="*60)
    
    # Configuraciones diferentes para cada tamaño
    configs = {
        "mochila_10": {
            "archivo": "mochila_10.csv",
            "nombre": "mochila_10",
            "temp_inicial": 50,
            "temp_final": 0.1,
            "alpha": 0.90,
            "iter_por_temp": 50,
            "reinicios": 2
        },
        "mochila_100": {
            "archivo": "mochila_100.csv",  # CORREGIDO: ahora usa el archivo correcto
            "nombre": "mochila_100",
            "temp_inicial": 200,
            "temp_final": 0.01,
            "alpha": 0.98,
            "iter_por_temp": 200,
            "reinicios": 3
        }
    }
    
    resultados = {}
    
    for config in configs.values():
        print(f"\n{'#'*50}")
        print(f"Resolviendo {config['nombre']}")
        print('#'*50)
        
        # Crear instancia con los archivos correctos
        mochila = crear_mochila(
            f"data/{config['archivo']}",
            "data/capacidades_mochila.txt",
            config['nombre']
        )
        
        print(f"Capacidad: {mochila.capacidad}")
        print(f"Objetos: {mochila.n}")
        print(f"Peso total disponible: {sum(o.peso for o in mochila.objetos)}")
        print(f"Valor total disponible: {sum(o.valor for o in mochila.objetos)}")
        print(f"Parámetros: Temp={config['temp_inicial']}, α={config['alpha']}")
        
        # Crear algoritmo optimizado
        sa_opt = SimulatedAnnealingOptimizado(
            mochila,
            temp_inicial=config['temp_inicial'],
            temp_final=config['temp_final'],
            alpha=config['alpha'],
            iteraciones_por_temp=config['iter_por_temp']
        )
        
        # Ejecutar
        inicio = time.time()
        solucion, iteraciones, valor, historial = sa_opt.buscar_con_reinicios(
            num_reinicios=config['reinicios'],
            verbose=True
        )
        tiempo = time.time() - inicio
        
        peso, _ = mochila.evaluar(solucion)
        
        print(f"\n--- RESULTADOS FINALES ---")
        print(f"Valor obtenido: {valor}")
        print(f"Peso: {peso}/{mochila.capacidad} ({peso/mochila.capacidad*100:.1f}%)")
        print(f"Porcentaje del valor total: {valor/sum(o.valor for o in mochila.objetos)*100:.1f}%")
        print(f"Iteraciones: {iteraciones}")
        print(f"Tiempo: {tiempo:.2f} segundos")
        
        # Mostrar estadísticas
        objetos_seleccionados = sum(solucion)
        print(f"Objetos seleccionados: {objetos_seleccionados}/{mochila.n}")
        
        # Mostrar algunos objetos seleccionados (primeros 20)
        seleccionados = [i+1 for i, incl in enumerate(solucion) if incl][:20]
        if seleccionados:
            print(f"Primeros objetos: {seleccionados}...")
        
        resultados[config['nombre']] = {
            'valor': valor,
            'peso': peso,
            'capacidad': mochila.capacidad,
            'valor_total': sum(o.valor for o in mochila.objetos),
            'iteraciones': iteraciones,
            'tiempo': tiempo
        }
    
    # Resumen comparativo
    print("\n" + "="*70)
    print("RESUMEN COMPARATIVO")
    print("="*70)
    print(f"{'Instancia':<15} {'Valor':<10} {'Peso':<15} {'% Valor':<10} {'Iteraciones':<15} {'Tiempo':<10}")
    print("-"*70)
    
    for nombre, res in resultados.items():
        pct_valor = res['valor']/res['valor_total']*100
        print(f"{nombre:<15} {res['valor']:<10} {res['peso']}/{res['capacidad']:<11} {pct_valor:<9.1f}% {res['iteraciones']:<15} {res['tiempo']:<10.2f}s")

if __name__ == "__main__":
    resolver_con_parametros_optimos()