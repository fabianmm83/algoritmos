#!/usr/bin/env python3
"""
Script para ejecutar el problema de la mochila
Ejecutar con: python run_mochila.py
"""

from mochila.main import resolver_mochila

if __name__ == "__main__":
    print("=== PROBLEMA 1: MOCHILA 0/1 ===")
    print("Iniciando resolución...\n")
    
    # Resolver mochila de 10 objetos
    sol_10, val_10, peso_10, hist_10 = resolver_mochila("mochila_10.csv", "mochila_10")
    
    # Resolver mochila de 100 objetos
    sol_100, val_100, peso_100, hist_100 = resolver_mochila("mochila_100.csv", "mochila_100")
    
    print("\n=== RESUMEN ===")
    print(f"Mochila 10: Valor={val_10}, Peso={peso_10}/38")
    print(f"Mochila 100: Valor={val_100}, Peso={peso_100}/1097")