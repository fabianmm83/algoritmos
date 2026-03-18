# ejercicios/E1/main.py

def explicar():
    respuestas = {
        "a": "Hill climbing (escalada simple) – porque con k=1 solo se mantiene el mejor vecino.",
        "b": "Búsqueda en haz infinita = BFS/DFS según la implementación de expansión.",
        "c": "Hill climbing determinista – solo acepta mejoras (T=0 ⇒ probabilidad 0 de aceptar peores).",
        "d": "Búsqueda aleatoria – siempre acepta cualquier movimiento (T=∞ ⇒ probabilidad 1).",
        "e": "Hill climbing con mutación – un solo individuo, solo hay operador de mutación."
    }
    for k, v in respuestas.items():
        print(f"{k}) {v}")

if __name__ == "__main__":
    explicar()