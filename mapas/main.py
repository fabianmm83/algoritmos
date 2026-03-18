import os
import sys
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from mapas.grafo import leer_adyacencias
from mapas.coloracion import es_bipartito, dsatur, backtracking_min_colores
from mapas.visualizacion import dibujar_grafo, dibujar_histograma_colores, dibujar_tabla_colores


def resolver_mapa(archivo, nombre):
    print(f"\n{'=' * 50}")
    print(f"Resolviendo mapa: {nombre}")
    print('=' * 50)

    grafo = leer_adyacencias(archivo)
    print(f"Número de países: {grafo.numero_nodos()}")

    # Verificar bipartito
    es_bip, colores_bip = es_bipartito(grafo)
    if es_bip:
        print("✅ El grafo es bipartito. Número cromático: 2")
        colores = colores_bip
        num_colores = 2
    else:
        print("⚠️ El grafo no es bipartito. Buscando coloración...")
        if grafo.numero_nodos() <= 10:
            print("🔍 Usando backtracking exacto...")
            colores, num_colores = backtracking_min_colores(grafo)
            if colores:
                print(f"🎨 Número cromático encontrado: {num_colores}")
            else:
                print("❌ Backtracking falló, usando DSATUR.")
                colores, num_colores = dsatur(grafo)
                print(f"🎨 DSATUR usó {num_colores} colores")
        else:
            print("🔍 Usando DSATUR (heurístico)...")
            colores, num_colores = dsatur(grafo)
            print(f"🎨 DSATUR usó {num_colores} colores")

    # Mostrar algunos resultados
    print("\n--- RESULTADOS ---")
    print(f"Número de colores utilizado: {num_colores}")
    if grafo.numero_nodos() <= 20:
        for nodo in sorted(grafo.lista_nodos()):
            print(f"{nodo}: color {colores[nodo]}")
    else:
        print("Primeros 10 países:")
        for nodo in sorted(grafo.lista_nodos())[:10]:
            print(f"{nodo}: color {colores[nodo]}")
        print("...")

    # Visualización
    if grafo.numero_nodos() <= 20:
        dibujar_grafo(grafo, colores, titulo=f"Mapa {nombre} - {num_colores} colores")
    else:
        dibujar_tabla_colores(colores)
        dibujar_histograma_colores(colores, titulo=f"Distribución en {nombre}")

    return colores, num_colores


def main():
    print("=" * 60)
    print("🎨 PROBLEMA 5: COLOREO DE MAPAS")
    print("=" * 60)

    base_path = os.path.join(os.path.dirname(__file__), '..', 'data')
    archivo_5 = os.path.join(base_path, 'mapa_5_paises_adyacencias.txt')
    archivo_100 = os.path.join(base_path, 'mapa_100_paises_adyacencias.txt')

    while True:
        print("\n📋 OPCIONES:")
        print("1. Resolver mapa de 5 países")
        print("2. Resolver mapa de 100 países")
        print("3. Resolver ambos")
        print("4. Salir")

        opcion = input("\n👉 Selecciona una opción: ")

        if opcion == '1':
            resolver_mapa(archivo_5, "5 países")
        elif opcion == '2':
            resolver_mapa(archivo_100, "100 países")
        elif opcion == '3':
            resolver_mapa(archivo_5, "5 países")
            resolver_mapa(archivo_100, "100 países")
        elif opcion == '4':
            print("👋 ¡Hasta luego!")
            break
        else:
            print("❌ Opción no válida")


if __name__ == "__main__":
    main()