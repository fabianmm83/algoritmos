# progreso_inicial.py
import pickle

# Tus datos guardados
datos = {
    'mejor_progreso': 202,  # 202 celdas completadas (236-34)
    'llamadas': 113434494,
    'min_vars': 34,
    'timestamp': 1700000000  # Puedes poner la fecha actual
}

# Guardar en formato pickle para que el resolvedor pueda cargarlo
with open('progreso_sudoku.pkl', 'wb') as f:
    pickle.dump(datos, f)

print("✅ Archivo 'progreso_sudoku.pkl' creado con tus datos")
print(f"   Progreso: {datos['mejor_progreso']}/236 celdas")
print(f"   Llamadas: {datos['llamadas']:,}")