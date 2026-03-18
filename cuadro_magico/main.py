import os
import sys
import time
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from cuadro_magico.modelo import CuadroMagico
from cuadro_magico.resolvedor import ResolvedorCuadroMagico
from cuadro_magico.visualizacion import dibujar_cuadro

def main():
    print("="*70)
    print("🧮 PROBLEMA 6: CUADRO MÁGICO 10×10")
    print("="*70)
    
    print("\n📋 ESPECIFICACIONES:")
    print("   • Tamaño: 10×10")
    print("   • Números: 1 al 100 (todos distintos)")
    print("   • Constante mágica: 505")
    print("   • Restricciones: filas, columnas y diagonales principales")
    
    print("\n🎯 ESTRATEGIA IMPLEMENTADA:")
    print("   • Backtracking con forward checking")
    print("   • MRV (Minimum Remaining Values)")
    print("   • Podas aritméticas por sumas parciales")
    print("   • Priorización de diagonales")
    print("   • Ordenamiento heurístico de valores")
    
    input("\n⏎ Presiona Enter para comenzar la búsqueda...")
    
    # Crear cuadro y resolvedor
    cuadro = CuadroMagico(10)
    resolvedor = ResolvedorCuadroMagico(cuadro)
    
    # Intentar resolver
    inicio = time.time()
    exito = resolvedor.resolver(tiempo_limite=3600)  # 1 hora límite
    tiempo_total = time.time() - inicio
    
    print("\n" + "="*70)
    print("📊 RESULTADOS FINALES")
    print("="*70)
    
    if exito:
        print("\n✅ ¡SOLUCIÓN COMPLETA ENCONTRADA!")
        cuadro.imprimir()
        try:
            from cuadro_magico.visualizacion import dibujar_cuadro
            dibujar_cuadro(cuadro, "Cuadro Mágico 10×10 - SOLUCIÓN")
        except:
            pass
    else:
        print("\n⚠️ No se encontró solución completa")
        resolvedor.mostrar_mejor_progreso()
        
        if resolvedor.mejor_tablero:
            try:
                from cuadro_magico.visualizacion import dibujar_cuadro
                cuadro_temp = CuadroMagico(10)
                cuadro_temp.tablero = resolvedor.mejor_tablero
                dibujar_cuadro(cuadro_temp, f"Cuadro Mágico 10×10 - {resolvedor.mejor_progreso}/100 celdas")
            except:
                pass
    
    print(f"\n📈 Estadísticas:")
    print(f"   • Tiempo total: {tiempo_total:.2f} segundos")
    print(f"   • Llamadas recursivas: {resolvedor.llamadas}")
    print(f"   • Mejor progreso: {resolvedor.mejor_progreso}/100 celdas")

if __name__ == "__main__":
    main()