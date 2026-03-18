# ejercicios/E2/main.py

def explicar():
    print("a) Espacio de creencias: cada estado de creencia es un conjunto de posibles posiciones")
    print("   consistentes con los perceptos. La búsqueda offline planifica sobre estos estados.")
    print("\nb) Perceptos posibles en (1,1): acciones legales pueden ser {Right, Down} o solo {Right}")
    print("   o solo {Down}. Son 3 perceptos distintos.")
    print("\nc) Primeras ramas del plan contingente:")
    print("   - Desde (1,1) si percibe {Right, Down} → dos ramas")
    print("   - Si percibe solo {Right} → una rama")
    print("   - Si percibe solo {Down} → una rama")
    print("   Estimación: el árbol crece exponencialmente con la profundidad.")

if __name__ == "__main__":
    explicar()