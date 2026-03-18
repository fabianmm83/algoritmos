import os
import sys
import time
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from sudoku.modelo import Sudoku
from sudoku.resolvedor import ResolvedorSudoku
from sudoku.visualizacion import dibujar_sudoku

def leer_archivo(ruta):
    try:
        with open(ruta, 'r', encoding='utf-8') as f:
            return f.read()
    except FileNotFoundError:
        print(f"❌ No se encontró el archivo: {ruta}")
        return None

def resolver_sudoku(archivo, tamaño, nombre, reanudar=False):
    print(f"\n{'='*50}")
    print(f"Resolviendo {nombre}")
    print('='*50)
    
    contenido = leer_archivo(archivo)
    if contenido is None:
        return
    
    sudoku = Sudoku(tamaño)
    sudoku.cargar_desde_texto(contenido)
    
    print("Tablero original:")
    sudoku.imprimir()
    
    vacias = sum(1 for i in range(tamaño) for j in range(tamaño) if sudoku.obtener_valor(i, j) == 0)
    print(f"Variables a asignar: {vacias}")
    
    resolvedor = ResolvedorSudoku(sudoku)
    inicio = time.time()
    
    try:
        exito = resolvedor.resolver(reanudar=reanudar)
        tiempo = time.time() - inicio
        
        if exito:
            print(f"\n✅ ¡SOLUCIÓN ENCONTRADA en {tiempo:.2f} segundos!")
            sudoku.imprimir()
            dibujar_sudoku(sudoku, f"{nombre} resuelto")
        else:
            print(f"\n❌ No se encontró solución después de {tiempo:.2f} segundos")
            
    except KeyboardInterrupt:
        print("\n\n⏸️ Búsqueda interrumpida")
        resolvedor.guardar_progreso()
        print("✅ Progreso guardado. Puedes reanudar después con 'reanudar=True'")
    
    print(f"\n📊 Estadísticas finales:")
    print(f"   Llamadas: {resolvedor.llamadas}")
    print(f"   Mejor progreso: {resolvedor.mejor_progreso}/{tamaño*tamaño} celdas")
    print(f"   Mínimo variables restantes: {resolvedor.min_variables_restantes}")

def main():
    print("="*60)
    print("🧩 SUDOKU 16x16 - VERSIÓN OPTIMIZADA")
    print("="*60)
    
    base_path = os.path.join(os.path.dirname(__file__), '..', 'data')
    archivo_16 = os.path.join(base_path, 'sudoku_16x16_es.txt')
    
    while True:
        print("\n📋 OPCIONES:")
        print("1. Nueva búsqueda (desde cero)")
        print("2. Reanudar búsqueda guardada")
        print("3. Salir")
        
        opcion = input("\n👉 Selecciona: ")
        
        if opcion == '1':
            resolver_sudoku(archivo_16, 16, "Sudoku 16x16", reanudar=False)
        elif opcion == '2':
            resolver_sudoku(archivo_16, 16, "Sudoku 16x16", reanudar=True)
        elif opcion == '3':
            print("👋 ¡Hasta luego!")
            break

if __name__ == "__main__":
    main()