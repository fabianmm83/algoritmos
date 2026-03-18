import copy
import pickle
import time
import os

class ResolvedorSudoku:
    def __init__(self, sudoku):
        self.sudoku = sudoku
        self.tamaño = sudoku.tamaño
        self.sub_tamaño = sudoku.sub_tamaño
        self.dominios = self._inicializar_dominios()
        self.llamadas = 0
        self.max_profundidad = 0
        self.min_variables_restantes = float('inf')
        self.mejor_tablero = None
        self.mejor_progreso = 0
        self.archivo_guardado = "progreso_sudoku.pkl"
        
    def _inicializar_dominios(self):
        """Crea el dominio inicial para cada celda vacía"""
        dominio_base = list(range(1, self.tamaño + 1))
        dominios = {}
        for i in range(self.tamaño):
            for j in range(self.tamaño):
                if not self.sudoku.es_fijo(i, j):
                    usados = set()
                    # Fila
                    for k in range(self.tamaño):
                        val = self.sudoku.obtener_valor(i, k)
                        if val != 0:
                            usados.add(val)
                    # Columna
                    for k in range(self.tamaño):
                        val = self.sudoku.obtener_valor(k, j)
                        if val != 0:
                            usados.add(val)
                    # Subcuadro
                    inicio_fila = (i // self.sub_tamaño) * self.sub_tamaño
                    inicio_col = (j // self.sub_tamaño) * self.sub_tamaño
                    for fi in range(inicio_fila, inicio_fila + self.sub_tamaño):
                        for fj in range(inicio_col, inicio_col + self.sub_tamaño):
                            val = self.sudoku.obtener_valor(fi, fj)
                            if val != 0:
                                usados.add(val)
                    dominio = [v for v in dominio_base if v not in usados]
                    if dominio:
                        dominios[(i, j)] = dominio
        return dominios
    
    def _seleccionar_variable_mrv(self, dominios):
        """MRV con peso adicional para celdas críticas"""
        if not dominios:
            return None
        
        min_len = self.tamaño + 1
        mejor_var = None
        mejor_peso = -1
        
        for var, dom in dominios.items():
            i, j = var
            len_dom = len(dom)
            
            # Peso extra para celdas más restrictivas
            peso = 0
            # Centro del tablero (más conectado)
            if 4 <= i <= 11 and 4 <= j <= 11:
                peso += 2
            
            if len_dom < min_len or (len_dom == min_len and peso > mejor_peso):
                min_len = len_dom
                mejor_var = var
                mejor_peso = peso
        
        return mejor_var
    
    def _ordenar_valores_lcv(self, var, valores, dominios):
        """
        LCV (Least Constraining Value)
        Ordena valores por los que menos restringen a otras variables
        """
        i, j = var
        puntuaciones = []
        
        for valor in valores:
            # Contar cuántas variables perderían este valor
            restricciones = 0
            for (vi, vj), dom in dominios.items():
                if (vi, vj) == var:
                    continue
                # Si está en misma fila, columna o subcuadro
                if vi == i or vj == j or (vi // self.sub_tamaño == i // self.sub_tamaño and vj // self.sub_tamaño == j // self.sub_tamaño):
                    if valor in dom:
                        restricciones += 1
            puntuaciones.append((restricciones, valor))
        
        # Ordenar por menor restricción (mejores primero)
        puntuaciones.sort()
        return [v for _, v in puntuaciones]
    
    def _poda_simetria(self, i, j, valor):
        """Evita explorar configuraciones simétricas equivalentes"""
        # Para la primera fila, mantener orden ascendente
        if i == 0 and j > 0:
            for k in range(j):
                if self.sudoku.tablero[0][k] != 0 and valor < self.sudoku.tablero[0][k]:
                    return False
        return True
    
    def _es_valido(self, i, j, valor):
        """Verifica si asignar valor es válido"""
        # Verificar fila
        for k in range(self.tamaño):
            if k != j and self.sudoku.obtener_valor(i, k) == valor:
                return False
        
        # Verificar columna
        for k in range(self.tamaño):
            if k != i and self.sudoku.obtener_valor(k, j) == valor:
                return False
        
        # Verificar subcuadro
        inicio_fila = (i // self.sub_tamaño) * self.sub_tamaño
        inicio_col = (j // self.sub_tamaño) * self.sub_tamaño
        for fi in range(inicio_fila, inicio_fila + self.sub_tamaño):
            for fj in range(inicio_col, inicio_col + self.sub_tamaño):
                if (fi != i or fj != j) and self.sudoku.obtener_valor(fi, fj) == valor:
                    return False
        
        return True
    
    def _forward_checking(self, var, valor, dominios):
        """Forward checking optimizado"""
        i, j = var
        nuevos_dominios = {}
        
        for (vi, vj), dom in dominios.items():
            if (vi, vj) == var:
                continue
            
            # Si está en misma fila, columna o subcuadro
            if vi == i or vj == j or (vi // self.sub_tamaño == i // self.sub_tamaño and vj // self.sub_tamaño == j // self.sub_tamaño):
                if valor in dom:
                    nuevo_dom = [v for v in dom if v != valor]
                    if not nuevo_dom:
                        return None
                    nuevos_dominios[(vi, vj)] = nuevo_dom
                else:
                    nuevos_dominios[(vi, vj)] = dom.copy()
            else:
                nuevos_dominios[(vi, vj)] = dom.copy()
        
        return nuevos_dominios
    
    def guardar_progreso(self):
        """Guarda el progreso actual en disco"""
        datos = {
            'mejor_tablero': self.mejor_tablero,
            'mejor_progreso': self.mejor_progreso,
            'llamadas': self.llamadas,
            'min_vars': self.min_variables_restantes,
            'timestamp': time.time()
        }
        with open(self.archivo_guardado, 'wb') as f:
            pickle.dump(datos, f)
        print(f"\n💾 Progreso guardado: {self.mejor_progreso} celdas ({self.llamadas} llamadas)")
    
    def cargar_progreso(self, archivo=None):
        """Carga progreso guardado"""
        if archivo:
            self.archivo_guardado = archivo
        
        if os.path.exists(self.archivo_guardado):
            with open(self.archivo_guardado, 'rb') as f:
                datos = pickle.load(f)
            
            self.mejor_tablero = datos['mejor_tablero']
            self.mejor_progreso = datos['mejor_progreso']
            self.llamadas = datos.get('llamadas', 0)
            self.min_variables_restantes = datos.get('min_vars', float('inf'))
            
            print(f"\n📂 Progreso cargado: {self.mejor_progreso} celdas")
            print(f"   Llamadas previas: {self.llamadas}")
            
            # Restaurar tablero si existe
            if self.mejor_tablero:
                for i in range(self.tamaño):
                    for j in range(self.tamaño):
                        if not self.sudoku.es_fijo(i, j):
                            self.sudoku.asignar(i, j, self.mejor_tablero[i][j])
            
            return True
        return False
    
    def _backtrack_con_dominios(self, dominios, profundidad=0):
        """Backtracking optimizado con LCV y guardado"""
        self.llamadas += 1
        
        # Guardado automático cada 1,000,000 llamadas
        if self.llamadas % 1000000 == 0:
            self.guardar_progreso()
        
        # Si no hay variables, éxito
        if not dominios:
            return True
        
        # Actualizar estadísticas
        vars_restantes = len(dominios)
        if vars_restantes < self.min_variables_restantes:
            self.min_variables_restantes = vars_restantes
            # Guardar mejor tablero
            self.mejor_tablero = copy.deepcopy(self.sudoku.tablero)
            self.mejor_progreso = self.tamaño*self.tamaño - vars_restantes
            print(f"\n🎯 NUEVO RÉCORD: {self.mejor_progreso} celdas (llamada {self.llamadas})")
            self.guardar_progreso()
        
        # Mostrar progreso cada 1,000,000 llamadas
        if self.llamadas % 1000000 == 0:
            print(f"  Progreso: {self.llamadas} llamadas, {vars_restantes} vars, prof {profundidad}")
        
        # Seleccionar variable con MRV
        var = self._seleccionar_variable_mrv(dominios)
        if var is None:
            return False
        
        i, j = var
        valores = dominios[var]
        
        # Ordenar valores con LCV
        valores_ordenados = self._ordenar_valores_lcv(var, valores, dominios)
        
        for valor in valores_ordenados:
            # Poda por simetría
            if not self._poda_simetria(i, j, valor):
                continue
            
            # Verificar validez básica
            if not self._es_valido(i, j, valor):
                continue
            
            # Asignar
            self.sudoku.asignar(i, j, valor)
            
            # Forward checking
            nuevos_dominios = self._forward_checking(var, valor, dominios)
            
            if nuevos_dominios is not None:
                if self._backtrack_con_dominios(nuevos_dominios, profundidad + 1):
                    return True
            
            # Deshacer
            self.sudoku.asignar(i, j, 0)
        
        return False
    
    def resolver(self, reanudar=False):
        """Ejecuta el resolvedor, opcionalmente reanudando"""
        self.llamadas = 0
        self.max_profundidad = 0
        self.min_variables_restantes = float('inf')
        
        if reanudar and self.cargar_progreso():
            print("🔄 Reanudando búsqueda desde progreso guardado")
        else:
            print("🔄 Comenzando nueva búsqueda")
        
        print(f"\n🎯 Resolviendo Sudoku {self.tamaño}×{self.tamaño}")
        return self._backtrack_con_dominios(self.dominios)