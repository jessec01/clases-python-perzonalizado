class Triangulo:
    """ clase triangulo con atributos base y altura, y un metodo area que devuelve el area del triangulo"""
    def __init__(self,base:float,altura:float):
        self.base = base
        self.altura = altura
    
    def area(self):
        return (self.base * self.altura) / 2