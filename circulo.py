import math
def areacirculo(radio:float)->float:
    """ funcion que devuelve el area de un circulo dado su radio"""
    pi = math.pi
    area = pi * radio ** 2
    return area