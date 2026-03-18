# ejercicios/E5/main.py

def backjumping():
    print("=== BACKJUMPING PARA 3-COLORACIÓN ===")
    print("Orden: A1, H, A4, F1, A2, F2, A3, T")
    print("Valores: R, G, B")
    print("\nPaso a paso:")
    print("1. A1 = R")
    print("2. H ≠ A1 → H = G")
    print("3. A4 ≠ H, A4 ≠ A3 (aún no) → A4 = R")
    print("4. F1 ≠ T (T aún no) → F1 = R")
    print("5. A2 ≠ A1, A2 ≠ H, A2 ≠ A3? (A3 no) → A2 = G")
    print("6. F2 ≠ T (T no) → F2 = R")
    print("7. A3 ≠ A2, A3 ≠ A4, A3 ≠ H → A3 = B")
    print("8. T ≠ H, T ≠ F1, T ≠ F2 → T = B")
    print("\nSolución encontrada sin conflictos.")

if __name__ == "__main__":
    backjumping()