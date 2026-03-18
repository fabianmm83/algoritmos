#!/usr/bin/env python3
"""
Ejecuta el problema del Cuadro Mágico 10×10
"""

import sys
import os

# Asegurar que podemos importar desde el directorio actual
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

try:
    from cuadro_magico.main import main
except ImportError as e:
    print(f"❌ Error al importar: {e}")
    print("\nVerifica que:")
    print("  1. La carpeta 'cuadro_magico' existe")
    print("  2. Dentro de 'cuadro_magico' hay un archivo '__init__.py' (vacío)")
    print("  3. Los archivos 'modelo.py', 'resolvedor.py', 'visualizacion.py' y 'main.py' existen")
    print("\nEstructura requerida:")
    print("  tarea2/")
    print("  ├── cuadro_magico/")
    print("  │   ├── __init__.py")
    print("  │   ├── modelo.py")
    print("  │   ├── resolvedor.py")
    print("  │   ├── visualizacion.py")
    print("  │   └── main.py")
    print("  └── run_cuadro_magico.py")
    sys.exit(1)

if __name__ == "__main__":
    main()