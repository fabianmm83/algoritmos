# crear_progreso_completo.py
import pickle
import time

# Crear un tablero vacío (16x16 con ceros)
tablero_vacio = [[0 for _ in range(16)] for _ in range(16)]

# Datos completos con TODOS los campos que necesita el resolvedor
datos = {
    'mejor_tablero': tablero_vacio,  # Tablero vacío (empezamos de cero)
    'mejor_progreso': 0,              # 0 celdas completadas
    'llamadas': 113434494,            # Tus llamadas guardadas
    'min_vars': 34,                    # Tu mínimo alcanzado
    'timestamp': time.time()
}

# Guardar en formato pickle
with open('progreso_sudoku.pkl', 'wb') as f:
    pickle.dump(datos, f)

print("✅ Archivo 'progreso_sudoku.pkl' creado CORRECTAMENTE")
print(f"   Campos guardados: {list(datos.keys())}")
print(f"   Llamadas: {datos['llamadas']:,}")
print(f"   Mejor progreso: {datos['mejor_progreso']} celdas")
print(f"   Mínimo vars: {datos['min_vars']}")

# Verificar que se puede leer
print("\n🔍 Verificando lectura...")
with open('progreso_sudoku.pkl', 'rb') as f:
    datos_leidos = pickle.load(f)
    print(f"   ✅ Archivo leído correctamente")
    print(f"   Campos: {list(datos_leidos.keys())}")