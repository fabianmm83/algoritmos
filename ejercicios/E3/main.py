# ejercicios/E3/main.py

def busqueda():
    print("=== FORMULACIÓN COMO BÚSQUEDA ===")
    print("Estado: cuadrícula parcialmente llena.")
    print("Acción: colocar una palabra en una posición (fila/columna).")
    print("Algoritmo: A* con heurística = número de casillas vacías.")
    print("Mejor llenar palabra por palabra (reduce ramificación).")

def csp():
    print("\n=== FORMULACIÓN COMO CSP ===")
    print("Variables = palabras (mejor) o letras.")
    print("Dominio = palabras del diccionario.")
    print("Restricciones = intersecciones entre palabras.")
    print("Mejor variables = palabras (menos variables, más estructura).")

if __name__ == "__main__":
    busqueda()
    csp()