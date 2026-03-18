#!/usr/bin/env python3
"""
N-Reinas - VERSIÓN CORREGIDA
Ejecutar con: python nreinas_visual_corregido.py
"""

import random
import time
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.widgets import Button, Slider
import numpy as np
from matplotlib.gridspec import GridSpec
import sys

class NReinasVisualCorregido:
    def __init__(self, n=8):
        self.n = n
        self.estado = None
        self.paso_actual = 0
        self.historial_estados = []
        self.historial_conflictos = []
        self.fig = None
        self.ax_tablero = None
        self.ax_conflictos = None
        self.ax_estadisticas = None
        self.animando = False
        self.pausa = False
        self.velocidad = 200
        self.max_iter = 10000
        self.mejor_conflictos = float('inf')
        self.reinicios = 0
        self.solucion_encontrada = False
        
    def contar_conflictos(self, estado):
        """
        Cuenta conflictos totales de forma CORRECTA y consistente.
        Una reina está en conflicto si comparte fila o diagonal con otra.
        """
        n = len(estado)
        conflictos = 0
        
        # Para cada par de reinas
        for i in range(n):
            for j in range(i + 1, n):
                if estado[i] == estado[j]:  # Misma fila
                    conflictos += 1
                elif abs(estado[i] - estado[j]) == abs(i - j):  # Diagonal
                    conflictos += 1
        
        return conflictos
    
    def reina_en_conflicto(self, estado, col):
        """
        Verifica si UNA REINA ESPECÍFICA está en conflicto.
        Una reina está en conflicto si comparte fila o diagonal con CUALQUIER otra.
        """
        n = len(estado)
        fila = estado[col]
        
        for i in range(n):
            if i != col:
                if estado[i] == fila:  # Misma fila
                    return True
                if abs(estado[i] - fila) == abs(i - col):  # Diagonal
                    return True
        
        return False  # No conflictos encontrados
    
    def obtener_reinas_en_conflicto(self, estado):
        """Retorna lista de columnas con reinas en conflicto"""
        return [col for col in range(self.n) if self.reina_en_conflicto(estado, col)]
    
    def estado_inicial(self):
        """Genera estado inicial aleatorio"""
        return [random.randint(0, self.n - 1) for _ in range(self.n)]
    
    def min_conflicts_paso_a_paso(self, max_iter=10000):
        """Algoritmo Min-Conflicts corregido"""
        self.max_iter = max_iter
        self.estado = self.estado_inicial()
        self.historial_estados = [self.estado.copy()]
        self.historial_conflictos = [self.contar_conflictos(self.estado)]
        self.mejor_conflictos = self.historial_conflictos[0]
        self.reinicios = 0
        self.solucion_encontrada = False
        
        inicio_total = time.time()
        iteraciones_sin_mejora = 0
        mejor_estado_visto = self.estado.copy()
        
        print(f"\n🎯 Buscando solución para {self.n}-Reinas...")
        print(f"📊 Conflictos iniciales: {self.historial_conflictos[0]}")
        
        for paso in range(max_iter):
            conflictos_totales = self.historial_conflictos[-1]
            
            # Verificar solución
            if conflictos_totales == 0:
                self.solucion_encontrada = True
                tiempo_total = time.time() - inicio_total
                print(f"\n✨ ¡SOLUCIÓN ENCONTRADA en {paso} pasos!")
                print(f"⏱️  Tiempo: {tiempo_total:.2f} segundos")
                print(f"🔄 Reinicios: {self.reinicios}")
                return True, paso
            
            # Actualizar mejor estado
            if conflictos_totales < self.mejor_conflictos:
                self.mejor_conflictos = conflictos_totales
                mejor_estado_visto = self.estado.copy()
                iteraciones_sin_mejora = 0
                
                if paso % 100 == 0:
                    print(f"📈 Paso {paso}: {conflictos_totales} conflictos")
            else:
                iteraciones_sin_mejora += 1
            
            # Reinicio si está estancado
            if iteraciones_sin_mejora > 500 and self.n > 20:
                self.reinicios += 1
                print(f"🔄 Reinicio #{self.reinicios} - Estancado en {conflictos_totales}")
                self.estado = self.estado_inicial()
                iteraciones_sin_mejora = 0
                continue
            
            # Encontrar reinas en conflicto
            reinas_conflicto = self.obtener_reinas_en_conflicto(self.estado)
            
            if not reinas_conflicto:
                continue
            
            # Elegir una reina en conflicto al azar
            col = random.choice(reinas_conflicto)
            
            # Encontrar la mejor fila para esta reina
            mejor_fila = self.estado[col]
            min_conflictos = self.contar_conflictos(self.estado)
            
            # Probar todas las filas
            for fila in range(self.n):
                if fila == self.estado[col]:
                    continue
                    
                estado_temp = self.estado.copy()
                estado_temp[col] = fila
                conflictos_temp = self.contar_conflictos(estado_temp)
                
                if conflictos_temp < min_conflictos:
                    min_conflictos = conflictos_temp
                    mejor_fila = fila
            
            # Mover la reina
            self.estado[col] = mejor_fila
            self.historial_estados.append(self.estado.copy())
            self.historial_conflictos.append(self.contar_conflictos(self.estado))
        
        tiempo_total = time.time() - inicio_total
        print(f"\n📊 Mejor resultado después de {max_iter} iteraciones:")
        print(f"   Conflictos mínimos: {self.mejor_conflictos}")
        print(f"   Reinicios: {self.reinicios}")
        print(f"   Tiempo: {tiempo_total:.2f} segundos")
        
        self.estado = mejor_estado_visto
        return False, max_iter

    
    
    def dibujar_tablero_8(self, ax):
        """Dibuja tablero para 8 reinas (VERSIÓN CORREGIDA)"""
        estado = self.historial_estados[self.paso_actual]
        conflictos = self.historial_conflictos[self.paso_actual]
        
        ax.clear()
        n = 8
        
        # Dibujar cuadrícula
        for i in range(n):
            for j in range(n):
                color = '#f0d9b5' if (i + j) % 2 == 0 else '#b58863'
                rect = patches.Rectangle((j, n-1-i), 1, 1, linewidth=1,
                                       edgecolor='black', facecolor=color)
                ax.add_patch(rect)
        
        # Dibujar números
        for i in range(n):
            ax.text(-0.3, n-1-i+0.5, str(i+1), ha='center', va='center', fontsize=8)
            ax.text(i+0.5, -0.3, str(i+1), ha='center', va='center', fontsize=8)
        
        # Verificar qué reinas están en conflicto
        reinas_conflicto = self.obtener_reinas_en_conflicto(estado)
        
        # Dibujar reinas
        for col in range(n):
            fila = estado[col]
            
            # Determinar color según conflicto
            if col in reinas_conflicto:
                color = 'red'  # Rojo = en conflicto
                edgecolor = 'darkred'
            else:
                color = 'green'  # Verde = sin conflictos
                edgecolor = 'darkgreen'
            
            # Círculo para la reina
            circle = patches.Circle((col + 0.5, n-1-fila + 0.5), 0.3,
                                  facecolor=color, edgecolor=edgecolor, linewidth=2)
            ax.add_patch(circle)
            
            # Texto 'Q'
            ax.text(col + 0.5, n-1-fila + 0.5, 'Q', ha='center', va='center',
                   fontsize=14, fontweight='bold', color='white')
        
        # Título
        ax.set_xlim(-1, n)
        ax.set_ylim(-1, n)
        ax.set_aspect('equal')
        
        estado_texto = "🎉 ¡SOLUCIÓN!" if conflictos == 0 else f"⚔️ Conflictos: {conflictos}"
        ax.set_title(f'Paso {self.paso_actual} - {estado_texto}', fontweight='bold')
    
    def dibujar_grafico_conflictos(self, ax):
        """Dibuja gráfico de evolución de conflictos"""
        ax.clear()
        
        pasos = range(len(self.historial_conflictos))
        ax.plot(pasos, self.historial_conflictos, 'b-', linewidth=1.5, label='Conflictos')
        
        # Marcar mejoras
        mejor_hasta_ahora = []
        min_actual = float('inf')
        for conf in self.historial_conflictos:
            if conf < min_actual:
                min_actual = conf
            mejor_hasta_ahora.append(min_actual)
        
        ax.plot(pasos, mejor_hasta_ahora, 'g--', linewidth=2, alpha=0.7, label='Mejor hasta ahora')
        
        ax.set_xlabel('Paso')
        ax.set_ylabel('Conflictos')
        ax.set_title('Evolución de Conflictos')
        ax.grid(True, alpha=0.3)
        ax.legend(loc='upper right')
        
        # Mostrar estadística actual
        ax.text(0.02, 0.98, f'Actual: {self.historial_conflictos[self.paso_actual]}',
               transform=ax.transAxes, verticalalignment='top',
               bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.5))
    
    def dibujar_estadisticas(self, ax):
        """Dibuja panel de estadísticas"""
        ax.clear()
        ax.axis('off')
        
        # Calcular cuántas reinas están en conflicto
        reinas_conflicto = self.obtener_reinas_en_conflicto(self.historial_estados[self.paso_actual])
        num_reinas_conflicto = len(reinas_conflicto)
        
        stats_text = f"""
        {'='*35}
        📊 ESTADÍSTICAS
        {'='*35}
        
        Tamaño: {self.n}x{self.n}
        Paso: {self.paso_actual}/{len(self.historial_estados)-1}
        
        Conflictos totales: {self.historial_conflictos[self.paso_actual]}
        Reinas en conflicto: {num_reinas_conflicto}
        Mejor histórico: {self.mejor_conflictos}
        
        {'🎉 ¡SOLUCIÓN ENCONTRADA!' if self.solucion_encontrada else '⏳ Buscando...'}
        Progreso: {self.paso_actual/self.max_iter*100:.1f}%
        Reinicios: {self.reinicios}
        """
        
        ax.text(0.1, 0.9, stats_text, transform=ax.transAxes,
               fontsize=10, verticalalignment='top',
               fontfamily='monospace',
               bbox=dict(boxstyle='round', facecolor='lightblue', alpha=0.3))
    
    def actualizar(self, event=None):
        """Actualiza la visualización"""
        if self.pausa:
            return
            
        if self.paso_actual < len(self.historial_estados) - 1:
            self.paso_actual += 1
        else:
            if self.animando:
                self.animando = False
                if hasattr(self, 'timer'):
                    self.timer.stop()
            return
        
        self.dibujar_tablero_8(self.ax_tablero)
        self.dibujar_grafico_conflictos(self.ax_conflictos)
        self.dibujar_estadisticas(self.ax_estadisticas)
        self.fig.canvas.draw_idle()
    
    def anterior(self, event):
        """Paso anterior"""
        if self.paso_actual > 0:
            self.paso_actual -= 1
            self.dibujar_tablero_8(self.ax_tablero)
            self.dibujar_grafico_conflictos(self.ax_conflictos)
            self.dibujar_estadisticas(self.ax_estadisticas)
            self.fig.canvas.draw_idle()
    
    def play(self, event):
        """Inicia animación"""
        self.animando = True
        self.pausa = False
        if hasattr(self, 'timer') and self.timer:
            self.timer.stop()
        self.timer = self.fig.canvas.new_timer(interval=self.velocidad)
        self.timer.add_callback(self.actualizar)
        self.timer.start()
    
    def pausar(self, event):
        """Pausa animación"""
        self.pausa = not self.pausa
        if hasattr(self, 'timer') and self.timer:
            if self.pausa:
                self.timer.stop()
            else:
                self.timer.start()
    
    def reiniciar(self, event):
        """Reinicia búsqueda"""
        self.paso_actual = 0
        self.animando = False
        if hasattr(self, 'timer') and self.timer:
            self.timer.stop()
        
        encontrado, pasos = self.min_conflicts_paso_a_paso(max_iter=self.max_iter)
        
        self.dibujar_tablero_8(self.ax_tablero)
        self.dibujar_grafico_conflictos(self.ax_conflictos)
        self.dibujar_estadisticas(self.ax_estadisticas)
        self.fig.canvas.draw_idle()
    
    def cambiar_velocidad(self, val):
        """Cambia velocidad"""
        self.velocidad = int(val)
        if hasattr(self, 'timer') and self.timer and self.animando and not self.pausa:
            self.timer.stop()
            self.timer = self.fig.canvas.new_timer(interval=self.velocidad)
            self.timer.add_callback(self.actualizar)
            self.timer.start()
    
    def visualizar(self):
        """Muestra visualización"""
        print(f"\n🎮 Resolviendo {self.n}-Reinas...")
        
        encontrado, pasos = self.min_conflicts_paso_a_paso(max_iter=self.max_iter)
        
        # Crear figura
        self.fig = plt.figure(figsize=(16, 9))
        gs = GridSpec(3, 3, figure=self.fig, height_ratios=[3, 3, 1])
        
        self.ax_tablero = self.fig.add_subplot(gs[0:2, 0:2])
        self.ax_conflictos = self.fig.add_subplot(gs[0:2, 2])
        self.ax_estadisticas = self.fig.add_subplot(gs[2, :])
        
        # Configurar botones
        plt.subplots_adjust(bottom=0.15, hspace=0.3, wspace=0.3)
        
        # Botones
        ax_anterior = plt.axes([0.2, 0.02, 0.08, 0.04])
        ax_play = plt.axes([0.29, 0.02, 0.08, 0.04])
        ax_pausa = plt.axes([0.38, 0.02, 0.08, 0.04])
        ax_reiniciar = plt.axes([0.47, 0.02, 0.08, 0.04])
        ax_salir = plt.axes([0.56, 0.02, 0.08, 0.04])
        ax_velocidad = plt.axes([0.7, 0.02, 0.2, 0.03])
        
        btn_anterior = Button(ax_anterior, '◀ Anterior')
        btn_play = Button(ax_play, '▶ Play')
        btn_pausa = Button(ax_pausa, '⏸️ Pausa')
        btn_reiniciar = Button(ax_reiniciar, '🔄 Reiniciar')
        btn_salir = Button(ax_salir, '✖ Salir')
        slider_velocidad = Slider(ax_velocidad, 'Velocidad', 50, 1000, 
                                  valinit=self.velocidad, valstep=50)
        
        # Conectar eventos
        btn_anterior.on_clicked(self.anterior)
        btn_play.on_clicked(self.play)
        btn_pausa.on_clicked(self.pausar)
        btn_reiniciar.on_clicked(self.reiniciar)
        btn_salir.on_clicked(lambda x: plt.close())
        slider_velocidad.on_changed(self.cambiar_velocidad)
        
        # Dibujar estado inicial
        self.dibujar_tablero_8(self.ax_tablero)
        self.dibujar_grafico_conflictos(self.ax_conflictos)
        self.dibujar_estadisticas(self.ax_estadisticas)
        
        self.fig.suptitle(f'Min-Conflicts para {self.n}-Reinas', fontsize=16, fontweight='bold')
        plt.show()
        
        return encontrado, pasos

def main():
    print("="*70)
    print("🎯 PROBLEMA 2: N-REINAS - VERSIÓN CORREGIDA")
    print("="*70)
    
    while True:
        print("\n📋 OPCIONES:")
        print("1. 8-Reinas")
        print("2. 100-Reinas (versión simplificada)")
        print("3. Salir")
        
        opcion = input("\n👉 Selecciona: ")
        
        if opcion == '1':
            visual = NReinasVisualCorregido(8)
            visual.max_iter = 5000
            visual.visualizar()
            
        elif opcion == '2':
            print("\n🔍 Nota: Para 100 reinas usaré versión simplificada")
            visual = NReinasVisualCorregido(100)
            visual.max_iter = 50000
            
            print(f"\n🎮 Resolviendo 100-Reinas (sin visualización)...")
            inicio = time.time()
            encontrado, pasos = visual.min_conflicts_paso_a_paso(max_iter=50000)
            tiempo = time.time() - inicio
            
            print(f"\n📊 Resultados:")
            print(f"   ¿Solución? {'SÍ' if encontrado else 'NO'}")
            print(f"   Mejor: {visual.mejor_conflictos} conflictos")
            print(f"   Tiempo: {tiempo:.2f}s")
            print(f"   Reinicios: {visual.reinicios}")
            
        elif opcion == '3':
            print("👋 ¡Hasta luego!")
            break

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n👋 Programa terminado")
        sys.exit(0)
        