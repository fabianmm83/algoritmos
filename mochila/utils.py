import csv
from typing import List
from .modelo import Objeto, Mochila

def leer_objetos(archivo_csv: str) -> List[Objeto]:
    """Lee objetos desde archivo CSV"""
    objetos = []
    with open(archivo_csv, 'r') as f:
        reader = csv.DictReader(f)
        for row in reader:
            objetos.append(Objeto(
                id=int(row['id_objeto']),
                peso=int(row['peso']),
                valor=int(row['valor'])
            ))
    return objetos

def leer_capacidad(archivo_txt: str, nombre_mochila: str) -> int:
    """
    Lee la capacidad de una mochila específica desde el archivo de capacidades.
    Ejemplo: "mochila_10 capacidad=38 (peso total=85)"
    """
    with open(archivo_txt, 'r') as f:
        for linea in f:
            if linea.startswith(nombre_mochila):
                # Extraer capacidad después de "capacidad="
                parte = linea.split('capacidad=')[1]
                capacidad = int(parte.split()[0])
                return capacidad
    raise ValueError(f"No se encontró capacidad para {nombre_mochila}")

def crear_mochila(archivo_csv: str, archivo_capacidades: str, nombre: str) -> Mochila:
    """Crea una instancia de Mochila desde archivos"""
    objetos = leer_objetos(archivo_csv)
    capacidad = leer_capacidad(archivo_capacidades, nombre)
    return Mochila(capacidad, objetos)