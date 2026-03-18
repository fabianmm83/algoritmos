# ejercicios/E7/main.py

def ac3_simulado():
    print("=== AC-3 CON WA=G, V=R ===")
    print("Supongamos grafo: WA, V, SA, NT, Q, NSW, T")
    print("Dominios iniciales: todos {R,G,B}")
    print("Asignación parcial: WA=G, V=R")
    print("\nPaso 1: Arco (SA, WA) → SA ≠ G → SA ∈ {R,B}")
    print("Paso 2: Arco (SA, V) → SA ≠ R → SA = B (único)")
    print("Paso 3: Arco (NT, SA) → NT ≠ B → NT ∈ {R,G}")
    print("Paso 4: Arco (NT, WA) → NT ≠ G → NT = R")
    print("Paso 5: Arco (Q, NT) → Q ≠ R → Q ∈ {G,B}")
    print("Paso 6: Arco (Q, SA) → Q ≠ B → Q = G")
    print("Paso 7: Arco (NSW, SA) → NSW ≠ B → NSW ∈ {R,G}")
    print("Paso 8: Arco (NSW, V) → NSW ≠ R → NSW = G")
    print("Paso 9: Arco (NSW, Q) → NSW ≠ G → ¡CONFLICTO! Dominio vacío")
    print("\n✅ AC-3 detecta inconsistencia sin backtracking.")

if __name__ == "__main__":
    ac3_simulado()