import csv
from dataclasses import dataclass
from typing import List, Tuple

@dataclass
class Objeto:
    id: int
    peso: int
    valor: int

class Mochila:
    def __init__(self, capacidad: int, objetos: List[Objeto]):
        self.capacidad = capacidad
        self.objetos = objetos
        self.n = len(objetos)
    
    def evaluar(self, solucion: List[int]) -> Tuple[int, int]:
        """
        Evalúa una solución binaria.
        Retorna: (peso_total, valor_total)
        """
        peso = 0
        valor = 0
        for i, incluido in enumerate(solucion):
            if incluido:
                peso += self.objetos[i].peso
                valor += self.objetos[i].valor
        return peso, valor
    
    def es_valida(self, solucion: List[int]) -> bool:
        """Verifica si la solución cumple la restricción de capacidad"""
        peso, _ = self.evaluar(solucion)
        return peso <= self.capacidad
    
    def funcion_objetivo(self, solucion: List[int]) -> int:
        """Retorna el valor total (para maximizar)"""
        peso, valor = self.evaluar(solucion)
        # Si excede capacidad, penalizamos fuertemente
        if peso > self.capacidad:
            return -1  # Penalización máxima
        return valor