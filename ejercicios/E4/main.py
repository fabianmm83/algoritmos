# ejercicios/E4/main.py

def modelar():
    print("=== CSP PARA HORARIOS ===")
    print("Variables: (clase, profesor, salón, horario)")
    print("Dominios:")
    print("  - profesores posibles para cada clase")
    print("  - salones disponibles")
    print("  - horarios posibles")
    print("Restricciones:")
    print("  1. Un profesor no puede dar dos clases en el mismo horario.")
    print("  2. Un salón no puede usarse en dos clases a la vez.")
    print("  3. Cada clase debe tener un profesor, salón y horario.")
    print("  4. El profesor debe estar calificado para la clase.")

if __name__ == "__main__":
    modelar()