import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from mochila.utils import crear_mochila
from mochila.algoritmos import SimulatedAnnealing, HillClimbing
import time

def resolver_mochila(nombre_csv: str, nombre_mochila: str):
    """Resuelve una instancia específica de la mochila"""
    print(f"\n{'='*50}")
    print(f"Resolviendo {nombre_mochila}")
    print('='*50)
    
    # Crear instancia
    mochila = crear_mochila(
        f"data/{nombre_csv}",
        "data/capacidades_mochila.txt",
        nombre_mochila
    )
    
    print(f"Capacidad: {mochila.capacidad}")
    print(f"Número de objetos: {mochila.n}")
    print(f"Peso total disponible: {sum(o.peso for o in mochila.objetos)}")
    print(f"Valor total disponible: {sum(o.valor for o in mochila.objetos)}")
    
    # Resolver con Simulated Annealing
    print("\n--- Simulated Annealing ---")
    sa = SimulatedAnnealing(
        mochila,
        temp_inicial=100.0,
        temp_final=0.01,
        alpha=0.95,
        iteraciones_por_temp=100
    )
    
    inicio = time.time()
    solucion, iteraciones, valor, historial = sa.buscar(verbose=False)
    tiempo = time.time() - inicio
    
    peso, _ = mochila.evaluar(solucion)
    
    print(f"Mejor valor encontrado: {valor}")
    print(f"Peso total: {peso} / {mochila.capacidad}")
    print(f"Capacidad utilizada: {peso/mochila.capacidad*100:.1f}%")
    print(f"Iteraciones: {iteraciones}")
    print(f"Tiempo: {tiempo:.2f} segundos")
    
    # Mostrar objetos seleccionados (solo si son pocos)
    seleccionados = [i+1 for i, incl in enumerate(solucion) if incl]
    if len(seleccionados) <= 20:
        print(f"Objetos seleccionados: {seleccionados}")
    
    # Resolver con Hill Climbing para comparar (solo para 10 objetos)
    if mochila.n <= 10:
        print("\n--- Hill Climbing (con reinicios) ---")
        hc = HillClimbing(mochila)
        inicio = time.time()
        solucion_hc, iter_hc, valor_hc = hc.buscar()
        tiempo_hc = time.time() - inicio
        
        peso_hc, _ = mochila.evaluar(solucion_hc)
        print(f"Mejor valor: {valor_hc}")
        print(f"Peso: {peso_hc}/{mochila.capacidad}")
        print(f"Iteraciones: {iter_hc}")
        print(f"Tiempo: {tiempo_hc:.2f} segundos")
    
    return solucion, valor, peso, historial

if __name__ == "__main__":
    print("=== PROBLEMA 1: MOCHILA 0/1 ===")
    
    # Resolver mochila de 10 objetos
    sol_10, val_10, peso_10, hist_10 = resolver_mochila("mochila_10.csv", "mochila_10")
    
    # Resolver mochila de 100 objetos
    sol_100, val_100, peso_100, hist_100 = resolver_mochila("mochila_100.csv", "mochila_100")