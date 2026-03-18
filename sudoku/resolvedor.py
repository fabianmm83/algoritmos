import copy

class ResolvedorSudoku:
    def __init__(self, sudoku):
        self.sudoku = sudoku
        self.tamaño = sudoku.tamaño
        self.sub_tamaño = sudoku.sub_tamaño
        self.dominios = self._inicializar_dominios()
        self.llamadas = 0
        self.max_profundidad = 0
        self.min_variables_restantes = float('inf')
        
    def _inicializar_dominios(self):
        """Crea el dominio inicial para cada celda vacía"""
        dominio_base = list(range(1, self.tamaño + 1))
        dominios = {}
        for i in range(self.tamaño):
            for j in range(self.tamaño):
                if not self.sudoku.es_fijo(i, j):
                    # Valores posibles: todos menos los que ya están en la misma fila, columna o subcuadro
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
                    if dominio:  # Solo añadir si tiene valores posibles
                        dominios[(i, j)] = dominio
        return dominios
    
    def _seleccionar_variable_mrv(self, dominios):
        """Selecciona la variable con el dominio más pequeño (MRV)"""
        if not dominios:
            return None
        min_len = self.tamaño + 1
        mejor_var = None
        for var, dom in dominios.items():
            if len(dom) < min_len:
                min_len = len(dom)
                mejor_var = var
        return mejor_var
    
    def _es_valido(self, i, j, valor):
        """Verifica si asignar valor en (i,j) es válido según el tablero actual"""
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
    
    def _encontrar_siguiente_variable(self):
        """Encuentra la siguiente celda vacía (para backtracking simple)"""
        for i in range(self.tamaño):
            for j in range(self.tamaño):
                if self.sudoku.obtener_valor(i, j) == 0:
                    return (i, j)
        return None
    
    def _backtrack_simple(self):
        """
        Backtracking simple sin dominios (para 9x9)
        """
        self.llamadas += 1
        
        # Encontrar siguiente celda vacía
        var = self._encontrar_siguiente_variable()
        if var is None:
            return True  # No hay más celdas vacías, solución encontrada
        
        i, j = var
        
        # Probar valores del 1 al 9
        for valor in range(1, self.tamaño + 1):
            if self._es_valido(i, j, valor):
                self.sudoku.asignar(i, j, valor)
                
                if self._backtrack_simple():
                    return True
                
                self.sudoku.asignar(i, j, 0)  # Deshacer
        
        return False
    
    def _forward_checking(self, var, valor, dominios):
        """
        Actualiza los dominios después de asignar var=valor.
        Retorna nuevos dominios o None si hay inconsistencia.
        """
        i, j = var
        nuevos_dominios = {}
        
        for (vi, vj), dom in dominios.items():
            if (vi, vj) == var:
                continue
            
            # Si la variable está en la misma fila, columna o subcuadro
            if vi == i or vj == j or (vi // self.sub_tamaño == i // self.sub_tamaño and vj // self.sub_tamaño == j // self.sub_tamaño):
                # Eliminar el valor asignado si está presente
                nuevo_dom = [v for v in dom if v != valor]
                if not nuevo_dom:
                    return None  # Dominio vacío, inconsistencia
                nuevos_dominios[(vi, vj)] = nuevo_dom
            else:
                nuevos_dominios[(vi, vj)] = dom.copy()
        
        return nuevos_dominios
    
    def _backtrack_con_dominios(self, dominios, profundidad=0):
        """
        Backtracking con forward checking usando dominios
        """
        self.llamadas += 1
        self.max_profundidad = max(self.max_profundidad, profundidad)
        
        # Si no hay variables, éxito
        if not dominios:
            return True
        
        # Actualizar mínimo de variables restantes
        if len(dominios) < self.min_variables_restantes:
            self.min_variables_restantes = len(dominios)
            if self.tamaño == 16:
                print(f"  🎯 Nuevo mínimo: {self.min_variables_restantes} variables en llamada {self.llamadas}")
        
        # Mostrar progreso cada 10000 llamadas para 16x16
        if self.tamaño == 16 and self.llamadas % 10000 == 0:
            print(f"  Progreso: {self.llamadas} llamadas, {len(dominios)} vars, prof {profundidad}")
        
        # Seleccionar variable con MRV
        var = self._seleccionar_variable_mrv(dominios)
        if var is None:
            return False
            
        i, j = var
        dominio_var = dominios[var]
        
        # Probar valores (podríamos ordenarlos con LCV aquí)
        for valor in dominio_var:
            # Verificar si el valor es válido en el tablero actual
            if self._es_valido(i, j, valor):
                # Asignar
                self.sudoku.asignar(i, j, valor)
                
                # Forward checking
                nuevos_dominios = self._forward_checking(var, valor, dominios)
                
                if nuevos_dominios is not None:
                    # Recursión
                    if self._backtrack_con_dominios(nuevos_dominios, profundidad + 1):
                        return True
                
                # Deshacer asignación
                self.sudoku.asignar(i, j, 0)
        
        return False
    
    def resolver(self):
        """Ejecuta backtracking con MRV y forward checking"""
        self.llamadas = 0
        self.max_profundidad = 0
        self.min_variables_restantes = float('inf')
        
        if self.tamaño == 9:
            print("Usando backtracking simple para 9x9...")
            return self._backtrack_simple()
        else:
            print("Usando backtracking con dominios para 16x16...")
            print(f"Dominios iniciales: {len(self.dominios)} variables")
            return self._backtrack_con_dominios(self.dominios)