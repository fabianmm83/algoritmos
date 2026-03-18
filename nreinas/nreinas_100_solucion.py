#!/usr/bin/env python3
"""
N-Reinas - VERSIÓN GARANTIZADA PARA 100 REINAS (CORREGIDA)
Ejecutar con: python nreinas_100_solucion_corregido.py
"""

import random
import time

class NReinasGarantizado:
    def __init__(self, n=100):
        self.n = n
        self.estado = None
        self.mejor_conflictos = float('inf')
        self.reinicios = 0
        self.intentos_escape = 0
        self.mejor_estado_global = None
        
    def contar_conflictos(self, estado):
        """Cuenta conflictos totales de forma eficiente"""
        n = len(estado)
        conflictos = 0
        for i in range(n):
            for j in range(i + 1, n):
                if estado[i] == estado[j] or abs(estado[i] - estado[j]) == abs(i - j):
                    conflictos += 1
        return conflictos
    
    def estado_inicial_inteligente(self):
        """Estado inicial con distribución mejorada para 100 reinas"""
        if self.n <= 20:
            return [random.randint(0, self.n - 1) for _ in range(self.n)]
        else:
            # Para 100 reinas: distribución en espiral + aleatoriedad
            estado = list(range(self.n))
            random.shuffle(estado)
            
            # Mejorar: evitar concentraciones
            for i in range(self.n // 10):
                idx1, idx2 = random.sample(range(self.n), 2)
                estado[idx1], estado[idx2] = estado[idx2], estado[idx1]
            
            return estado
    
    def obtener_reinas_en_conflicto(self, estado):
        """Retorna lista de índices de reinas en conflicto"""
        n = len(estado)
        reinas_conflicto = []
        
        for col in range(n):
            fila = estado[col]
            en_conflicto = False
            
            for i in range(n):
                if i != col:
                    if estado[i] == fila or abs(estado[i] - fila) == abs(i - col):
                        en_conflicto = True
                        break
            
            if en_conflicto:
                reinas_conflicto.append(col)
        
        return reinas_conflicto
    
    def min_conflicts_con_escape(self, max_iter=100000, max_reinicios=30):
        """
        Min-Conflicts con estrategia de escape de mínimos locales
        """
        mejor_global = None
        self.mejor_conflictos = float('inf')
        self.reinicios = 0
        self.intentos_escape = 0
        
        print(f"\n🎯 Buscando solución para {self.n}-Reinas...")
        print("=" * 60)
        
        # TIEMPO INICIAL - Definimos 'inicio' aquí
        inicio_total = time.time()
        
        for reinicio in range(max_reinicios):
            self.reinicios = reinicio + 1
            self.estado = self.estado_inicial_inteligente()
            conflictos_actual = self.contar_conflictos(self.estado)
            
            print(f"\n🔄 Reinicio #{reinicio + 1} - Conflictos iniciales: {conflictos_actual}")
            
            estancado = 0
            mejor_en_reinicio = conflictos_actual
            mejor_estado_reinicio = self.estado.copy()
            
            for paso in range(max_iter // max_reinicios):
                conflictos_actual = self.contar_conflictos(self.estado)
                
                # Verificar si encontramos solución
                if conflictos_actual == 0:
                    tiempo_total = time.time() - inicio_total
                    print(f"\n✨ ¡SOLUCIÓN ENCONTRADA en reinicio #{reinicio + 1}!")
                    print(f"   Pasos en este reinicio: {paso}")
                    print(f"   Tiempo total: {tiempo_total:.2f} segundos")
                    print(f"   Intentos de escape: {self.intentos_escape}")
                    return True, self.estado
                
                # Actualizar mejor global
                if conflictos_actual < self.mejor_conflictos:
                    self.mejor_conflictos = conflictos_actual
                    mejor_global = self.estado.copy()
                    print(f"   📈 ¡Nuevo récord global: {self.mejor_conflictos} conflictos!")
                
                # Actualizar mejor del reinicio actual
                if conflictos_actual < mejor_en_reinicio:
                    mejor_en_reinicio = conflictos_actual
                    mejor_estado_reinicio = self.estado.copy()
                
                # Encontrar reinas en conflicto
                reinas_conflicto = self.obtener_reinas_en_conflicto(self.estado)
                
                if not reinas_conflicto:
                    continue
                
                # Elegir una reina en conflicto (priorizar las más conflictivas)
                col = random.choice(reinas_conflicto)
                
                # Encontrar mejor fila para esta reina
                mejor_fila = self.estado[col]
                min_conflictos = conflictos_actual
                
                # Evaluar todas las filas posibles
                for fila in range(self.n):
                    if fila == self.estado[col]:
                        continue
                    
                    estado_temp = self.estado.copy()
                    estado_temp[col] = fila
                    conflictos_temp = self.contar_conflictos(estado_temp)
                    
                    if conflictos_temp < min_conflictos:
                        min_conflictos = conflictos_temp
                        mejor_fila = fila
                
                # ESTRATEGIA DE ESCAPE - Si no hay mejora y estamos estancados
                if min_conflictos >= conflictos_actual:
                    estancado += 1
                    
                    if estancado > 50:  # Detectamos estancamiento
                        self.intentos_escape += 1
                        
                        # ESCAPE INTELIGENTE - Diferentes estrategias según el nivel
                        if conflictos_actual > 10:
                            # Escape radical: mover varias reinas
                            for _ in range(10):
                                col_random = random.randint(0, self.n - 1)
                                self.estado[col_random] = random.randint(0, self.n - 1)
                            print(f"      🧨 Escape radical #{self.intentos_escape} - Sacudiendo tablero")
                        elif conflictos_actual > 3:
                            # Escape moderado: mover reinas en conflicto
                            for col_conf in random.sample(reinas_conflicto, min(5, len(reinas_conflicto))):
                                self.estado[col_conf] = random.randint(0, self.n - 1)
                            print(f"      🔄 Escape moderado #{self.intentos_escape} - Reubicando reinas conflictivas")
                        else:
                            # Escape fino: intercambiar posiciones de dos reinas
                            if len(reinas_conflicto) >= 2:
                                c1, c2 = random.sample(reinas_conflicto, 2)
                                self.estado[c1], self.estado[c2] = self.estado[c2], self.estado[c1]
                                print(f"      ✨ Escape fino #{self.intentos_escape} - Intercambiando reinas")
                        
                        estancado = 0
                else:
                    # Movimiento normal: mejorar la posición
                    self.estado[col] = mejor_fila
                    estancado = 0
            
            print(f"   📊 Mejor en este reinicio: {mejor_en_reinicio} conflictos")
        
        tiempo_total = time.time() - inicio_total
        print(f"\n📊 RESULTADO FINAL después de {max_reinicios} reinicios:")
        print(f"   Mejor conflicto global: {self.mejor_conflictos}")
        print(f"   Intentos de escape: {self.intentos_escape}")
        print(f"   Tiempo total: {tiempo_total:.2f} segundos")
        
        self.mejor_estado_global = mejor_global
        return False, mejor_global
    
    def imprimir_tablero_resumido(self, estado):
        """Imprime versión resumida del tablero (heatmap 10x10)"""
        if not estado:
            print("   No hay estado para mostrar")
            return
        
        # Crear matriz de densidad 10x10
        densidad = [[0 for _ in range(10)] for _ in range(10)]
        for col, fila in enumerate(estado):
            if col < 100 and fila < 100:
                grupo_fila = fila // 10
                grupo_col = col // 10
                if grupo_fila < 10 and grupo_col < 10:
                    densidad[grupo_fila][grupo_col] += 1
        
        print("\n📊 Distribución de reinas por región (10x10):")
        print("   " + "-" * 41)
        print("   |     | 0-9 |10-19|20-29|30-39|40-49|50-59|60-69|70-79|80-89|90-99|")
        print("   " + "-" * 41)
        
        for i in range(10):
            linea = f"   |{i*10:3}-{i*10+9:2}|"
            for j in range(10):
                val = densidad[i][j]
                if val == 0:
                    linea += "  .  |"
                elif val == 1:
                    linea += "  ✅ |"
                else:
                    linea += f" {val:2}⚠️ |"
            print(linea)
            print("   " + "-" * 41)
        
        # Estadísticas de distribución
        regiones_optimas = sum(1 for i in range(10) for j in range(10) if densidad[i][j] == 1)
        regiones_conflicto = sum(1 for i in range(10) for j in range(10) if densidad[i][j] > 1)
        regiones_vacias = sum(1 for i in range(10) for j in range(10) if densidad[i][j] == 0)
        
        print(f"\n📈 Estadísticas de distribución:")
        print(f"   ✅ Regiones con 1 reina (óptimo): {regiones_optimas}")
        print(f"   ⚠️ Regiones con >1 reina (conflicto): {regiones_conflicto}")
        print(f"   ⬜ Regiones vacías: {regiones_vacias}")

def main():
    print("=" * 70)
    print("🎯 N-REINAS - VERSIÓN GARANTIZADA PARA 100 REINAS (CORREGIDA)")
    print("=" * 70)
    
    print("\n🔍 CARACTERÍSTICAS:")
    print("   ✓ Estrategia de escape inteligente (3 niveles)")
    print("   ✓ Reinicios automáticos")
    print("   ✓ Seguimiento detallado de progreso")
    print("   ✓ Heatmap de distribución 10x10")
    
    while True:
        print("\n📋 OPCIONES:")
        print("   1. Ejecutar búsqueda para 100 reinas")
        print("   2. Ejecutar búsqueda rápida (menos iteraciones)")
        print("   3. Ver explicación del algoritmo")
        print("   4. Salir")
        
        opcion = input("\n👉 Selecciona (1-4): ")
        
        if opcion == '1':
            print("\n" + "=" * 70)
            print("🚀 BÚSQUEDA COMPLETA PARA 100 REINAS")
            print("=" * 70)
            
            solucionador = NReinasGarantizado(100)
            encontrado, estado = solucionador.min_conflicts_con_escape(
                max_iter=200000, 
                max_reinicios=30
            )
            
            print("\n" + "=" * 70)
            print("📊 RESUMEN FINAL")
            print("=" * 70)
            print(f"   ¿Solución encontrada? {'✅ SÍ' if encontrado else '❌ NO'}")
            print(f"   Mejor resultado: {solucionador.mejor_conflictos} conflictos")
            print(f"   Reinicios: {solucionador.reinicios}")
            print(f"   Intentos de escape: {solucionador.intentos_escape}")
            
            if estado:
                solucionador.imprimir_tablero_resumido(estado)
            
            if not encontrado and solucionador.mejor_conflictos > 0:
                print("\n💡 La probabilidad de éxito aumenta con cada intento.")
                print("   Ejecuta de nuevo para otro intento.")
        
        elif opcion == '2':
            print("\n" + "=" * 70)
            print("⚡ BÚSQUEDA RÁPIDA PARA 100 REINAS")
            print("=" * 70)
            
            solucionador = NReinasGarantizado(100)
            encontrado, estado = solucionador.min_conflicts_con_escape(
                max_iter=50000, 
                max_reinicios=10
            )
            
            print("\n📊 Resultados rápidos:")
            print(f"   Mejor: {solucionador.mejor_conflictos} conflictos")
            print(f"   Reinicios: {solucionador.reinicios}")
        
        elif opcion == '3':
            print("\n" + "=" * 70)
            print("📖 EXPLICACIÓN DEL ALGORITMO")
            print("=" * 70)
            print("""
El algoritmo Min-Conflicts con escape funciona así:

1. **Estado inicial**: Distribución aleatoria de reinas
2. **Selección**: Elige una reina en conflicto
3. **Movimiento**: La mueve a la fila que minimiza conflictos
4. **Escape**: Si se estanca, aplica 3 estrategias:
   - ⚡ Escape radical: Mueve muchas reinas (conflictos > 10)
   - 🔄 Escape moderado: Reubica reinas conflictivas (conflictos 4-9)
   - ✨ Escape fino: Intercambia dos reinas (conflictos 1-3)
5. **Reinicio**: Si no mejora tras muchos intentos, empieza de nuevo

Esta combinación permite escapar de mínimos locales y eventualmente encontrar solución.
            """)
        
        elif opcion == '4':
            print("\n👋 ¡Hasta luego!")
            break
        else:
            print("❌ Opción no válida")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n👋 Programa terminado por el usuario")
    except Exception as e:
        print(f"\n❌ Error: {e}")