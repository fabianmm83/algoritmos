"""
Módulo de visualización interactiva con matplotlib.
"""

import matplotlib.pyplot as plt
import matplotlib.animation as animation
from matplotlib.widgets import Button, Slider, RadioButtons
from .juego import JuegoVida


class VisualizadorJuegoVida:
    def __init__(self, filas=15, columnas=15):
        self.juego = JuegoVida(filas, columnas)
        self.fig, self.ax = plt.subplots(figsize=(8, 8))
        self.animacion = None
        self.animando = False
        self.intervalo = 200  # ms entre generaciones
        self.juego.inicializar_aleatorio()

        # Configurar el gráfico
        self.im = self.ax.imshow(self.juego.tablero, cmap='gray', vmin=0, vmax=1, interpolation='nearest')
        self.ax.set_title(f"Generación: {self.juego.generacion}")
        self.ax.set_xticks([])
        self.ax.set_yticks([])

        # Añadir contorno de cuadrícula
        self.ax.grid(which='major', color='black', linestyle='-', linewidth=0.5)
        self.ax.set_xticks([x - 0.5 for x in range(1, self.juego.columnas)], minor=True)
        self.ax.set_yticks([y - 0.5 for y in range(1, self.juego.filas)], minor=True)
        self.ax.grid(which='minor', color='black', linestyle='-', linewidth=0.5)

        # Conectar evento de clic para alternar células
        self.cid = self.fig.canvas.mpl_connect('button_press_event', self.on_click)

        # Crear controles
        self.crear_controles()

    def crear_controles(self):
        """Crea botones y sliders interactivos."""
        plt.subplots_adjust(bottom=0.25)

        # Botones de control
        ax_play = plt.axes([0.2, 0.1, 0.1, 0.05])
        ax_pausa = plt.axes([0.32, 0.1, 0.1, 0.05])
        ax_paso = plt.axes([0.44, 0.1, 0.1, 0.05])
        ax_reiniciar = plt.axes([0.56, 0.1, 0.1, 0.05])
        ax_limpiar = plt.axes([0.68, 0.1, 0.1, 0.05])

        self.btn_play = Button(ax_play, '▶ Play')
        self.btn_pausa = Button(ax_pausa, '⏸️ Pausa')
        self.btn_paso = Button(ax_paso, '⏩ Paso')
        self.btn_reiniciar = Button(ax_reiniciar, '🔄 Aleatorio')
        self.btn_limpiar = Button(ax_limpiar, '🧹 Limpiar')

        self.btn_play.on_clicked(self.play)
        self.btn_pausa.on_clicked(self.pausa)
        self.btn_paso.on_clicked(self.paso)
        self.btn_reiniciar.on_clicked(self.reiniciar_aleatorio)
        self.btn_limpiar.on_clicked(self.limpiar)

        # Slider de velocidad
        ax_vel = plt.axes([0.2, 0.02, 0.5, 0.03])
        self.slider_vel = Slider(ax_vel, 'Velocidad (ms)', 50, 500, valinit=self.intervalo, valstep=10)
        self.slider_vel.on_changed(self.cambiar_velocidad)

        # RadioButtons para patrones predefinidos
        ax_radio = plt.axes([0.02, 0.4, 0.15, 0.3])
        self.radio = RadioButtons(ax_radio, ('Aleatorio', 'Planeador', 'Bloque', 'Oscilador'))
        self.radio.on_clicked(self.seleccionar_patron)

    def actualizar_grafico(self):
        """Actualiza la imagen y el título."""
        self.im.set_data(self.juego.tablero)
        self.ax.set_title(f"Generación: {self.juego.generacion}")
        self.fig.canvas.draw_idle()

    def animar(self, frame):
        """Función llamada por animation.FuncAnimation."""
        self.juego.siguiente_generacion()
        self.im.set_data(self.juego.tablero)
        self.ax.set_title(f"Generación: {self.juego.generacion}")
        return [self.im]

    def play(self, event):
        """Inicia la animación."""
        if not self.animando:
            self.animando = True
            self.animacion = animation.FuncAnimation(
                self.fig, self.animar, interval=self.intervalo, blit=False, cache_frame_data=False
            )
            self.fig.canvas.draw_idle()

    def pausa(self, event):
        """Pausa la animación."""
        if self.animacion:
            self.animacion.event_source.stop()
            self.animando = False

    def paso(self, event):
        """Avanza una generación manualmente."""
        if self.animando:
            self.pausa(event)
        self.juego.siguiente_generacion()
        self.actualizar_grafico()

    def reiniciar_aleatorio(self, event):
        """Reinicia con un patrón aleatorio."""
        self.pausa(event)
        self.juego.inicializar_aleatorio()
        self.actualizar_grafico()

    def limpiar(self, event):
        """Limpia el tablero."""
        self.pausa(event)
        self.juego.limpiar()
        self.actualizar_grafico()

    def cambiar_velocidad(self, val):
        """Cambia la velocidad de la animación."""
        self.intervalo = int(val)
        if self.animando and self.animacion:
            self.animacion.event_source.interval = self.intervalo

    def seleccionar_patron(self, label):
        """Selecciona un patrón predefinido."""
        self.pausa(None)
        if label == 'Aleatorio':
            self.juego.inicializar_aleatorio()
        elif label == 'Planeador':
            self.juego.inicializar_glider()
        elif label == 'Bloque':
            self.juego.inicializar_bloque()
        elif label == 'Oscilador':
            self.juego.inicializar_oscilador()
        self.actualizar_grafico()

    def on_click(self, event):
        """Maneja clics en el tablero para alternar células."""
        if event.inaxes == self.ax:
            # Convertir coordenadas del clic a índices de la cuadrícula
            col = int(round(event.xdata))
            fila = int(round(event.ydata))
            if 0 <= fila < self.juego.filas and 0 <= col < self.juego.columnas:
                self.juego.alternar_celula(fila, col)
                self.actualizar_grafico()

    def mostrar(self):
        """Muestra la ventana interactiva."""
        plt.show()