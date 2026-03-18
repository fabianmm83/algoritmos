# run_ejercicios.py

import subprocess
import os

ejercicios = [
    ("E1", "Casos especiales de algoritmos"),
    ("E2", "Plan contingente y creencias"),
    ("E3", "Crucigrama (dos formulaciones)"),
    ("E4", "Asignación de horarios (CSP)"),
    ("E5", "Backjumping en coloreo"),
    ("E6", "MRV + LCV"),
    ("E7", "AC-3 y detección de inconsistencia")
]

def main():
    print("="*60)
    print("🧪 EJERCICIOS E1 A E7")
    print("="*60)
    
    for i, (carpeta, desc) in enumerate(ejercicios, 1):
        print(f"\n📋 {i}. {desc}")
        input("⏎ Presiona Enter para ejecutar...")
        print("-"*40)
        subprocess.run(["python", f"ejercicios/{carpeta}/main.py"])
        print("-"*40)

if __name__ == "__main__":
    main()