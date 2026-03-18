# ejercicios/E6/main.py

def explicar():
    print("=== MRV + LCV ===")
    print("MRV (Minimum Remaining Values): elige la variable con menos opciones.")
    print("  → Reduce el factor de ramificación pronto.")
    print("  → Detecta inconsistencias temprano.")
    print("\nLCV (Least Constraining Value): ordena valores probando primero")
    print("  los que menos restringen a otras variables.")
    print("  → Deja más opciones para asignaciones futuras.")
    print("  → Aumenta probabilidad de encontrar solución sin backtracking.")
    print("\nCombinación: MRV poda el árbol, LCV guía la búsqueda a ramas prometedoras.")

if __name__ == "__main__":
    explicar()