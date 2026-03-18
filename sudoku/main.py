import os
import sys
import time
import signal
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from sudoku.modelo import Sudoku
from sudoku.resolvedor import ResolvedorSudoku
from sudoku.visualizacion import dibujar_sudoku

def leer_archivo(ruta):
    """Lee el contenido de un archivo de texto"""
    try:
        with open(ruta, 'r', encoding='utf-8') as f:
            return f.read()
    except FileNotFoundError:
        print(f"❌ No se encontró el archivo: {ruta}")
        return None

def resolver_sudoku(archivo, tamaño, nombre):
    print(f"\n{'='*50}")
    print(f"Resolviendo {nombre}")
    print('='*50)
    
    # Leer archivo
    contenido = leer_archivo(archivo)
    if contenido is None:
        return
    
    # Cargar tablero
    sudoku = Sudoku(tamaño)
    print("Cargando tablero...")
    sudoku.cargar_desde_texto(contenido)
    
    print("Tablero original:")
    sudoku.imprimir()
    
    # Contar celdas vacías
    vacias = sum(1 for i in range(tamaño) for j in range(tamaño) if sudoku.obtener_valor(i, j) == 0)
    print(f"Variables a asignar: {vacias}")
    
    # Resolver
    resolvedor = ResolvedorSudoku(sudoku)
    inicio = time.time()
    
    try:
        exito = resolvedor.resolver()
        tiempo = time.time() - inicio
        
        if exito:
            print(f"✅ Solución encontrada en {tiempo:.2f} segundos")
            print("Tablero resuelto:")
            sudoku.imprimir()
            print(f"Número de llamadas recursivas: {resolvedor.llamadas}")
            print(f"Profundidad máxima: {resolvedor.max_profundidad}")
            dibujar_sudoku(sudoku, f"{nombre} resuelto")
        else:
            print(f"❌ No se encontró solución en {tiempo:.2f} segundos")
            print(f"Número de llamadas recursivas: {resolvedor.llamadas}")
    except KeyboardInterrupt:
        print("\n\n⏸️ Búsqueda interrumpida por el usuario")
        tiempo = time.time() - inicio
        print(f"Tiempo parcial: {tiempo:.2f} segundos")
        print(f"Llamadas realizadas: {resolvedor.llamadas}")
        print(f"Mejor progreso: {resolvedor.min_variables_restantes} variables restantes")
        print(f"Profundidad máxima: {resolvedor.max_profundidad}")

def main():
    print("="*60)
    print("🧩 PROBLEMA 3 y 4: SUDOKU 9x9 y 16x16")
    print("="*60)
    
    # Rutas de archivos
    base_path = os.path.join(os.path.dirname(__file__), '..', 'data')
    archivo_9 = os.path.join(base_path, 'sudoku_9x9_es.txt')
    archivo_16 = os.path.join(base_path, 'sudoku_16x16_es.txt')
    
    while True:
        print("\n📋 OPCIONES:")
        print("1. Resolver Sudoku 9x9")
        print("2. Resolver Sudoku 16x16 (Hexadoku)")
        print("3. Resolver ambos")
        print("4. Salir")
        
        opcion = input("\n👉 Selecciona una opción: ")
        
        if opcion == '1':
            resolver_sudoku(archivo_9, 9, "Sudoku 9x9")
        elif opcion == '2':
            resolver_sudoku(archivo_16, 16, "Sudoku 16x16")
        elif opcion == '3':
            resolver_sudoku(archivo_9, 9, "Sudoku 9x9")
            resolver_sudoku(archivo_16, 16, "Sudoku 16x16")
        elif opcion == '4':
            print("👋 ¡Hasta luego!")
            break
        else:
            print("❌ Opción no válida")

if __name__ == "__main__":
    main()