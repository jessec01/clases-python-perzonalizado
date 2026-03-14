#funciones
#PEP8: guia de estilo para escribir codigo python
#type hinting: es una forma de indicar el tipo de dato que se espera en una variable o en el retorno de una funcion

#def suma(x:float,y:float)->float:
#definicion de funciones
"""def resta():
    return 10-5    
print(resta())
print(resta())
print(resta())
print(resta())      
"""
#funciones que reciben parametros
#en otras funciones 
"""
def suma(x:float,y:float)->float:
    return x+y
def multiplicacion(x:float,y:float)->float:
    return suma(x,y)*2
#primera llamada a la funcion suma
print(multiplicacion(2,3))
print(multiplicacion(4,5))
"""
#recursividad: es una tecnica de programacion en la que una funcion se llama a si misma para resolver un problema
"""
def factorial(n:int)->int:
    if n==0:
        return 1
    else:
        return n*factorial(n-1)
"""
#print(factorial(5))
#class como una receta de cocina 
#propiedades:
#atributos
#metodos:
#contructor
#objeto instancia de una clase
#la comida 
class Persona:
    """ clase persona con atributos nombre y edad, y un metodo saludar que devuelve un saludo con el nombre y la edad de la persona"""
    def __init__(self,nombre:str,edad:int):
        """constructor de la clase persona que recibe el nombre y la edad de la persona 
        y los asigna a los atributos de la clase"""
        #atributos de la clase
        self.nombre=nombre
        self.edad=edad
        #print(self.saludar())
    def saludar(self,apellido:str="Perez")->str:
        """metodo saludar que devuelve un saludo con el nombre y la edad de la persona"""
        #python 3.6 f-string: es una forma de formatear cadenas de texto en python, se utiliza para insertar variables dentro de una cadena de texto
        return f"Hola, mi nombre es {self.nombre} y tengo {self.edad} años"
    """def saludo(self):
        self.saludar()
     """   
#def __init__ 
#funcion dunder: es una funcion especial que se ejecuta automaticamente cuando se crea un objeto de la clase, se utiliza para inicializar los atributos de la clase
#instancia de la clase persona
#alumno=Persona("Juan",20)
#print(alumno.saludo())
#print(alumno.saludar())
nombre="Maria"
nombre=nombre+" Perez"
edad=30
#print(f"Hola, mi nombre es {nombre}")
#print(f"Hola, mi nombre es {nombre} y tengo {edad} años")
#python 2.7 f tring: es una forma de formatear cadenas de texto en python, se utiliza para insertar variables dentro de una cadena de texto



#Entrada de datos
#Proceso
#Salida de datos


#uso input
"""
edad=int(input("Ingrese su edad: "))
altura=float(input("Ingrese su altura: "))
nombre=input("Ingrese su nombre: ")
edad=edad+1
print(f"El proximo año tendras {edad} años")
"""
#from hace referencia a un modulo o archivo que contiene funciones o clases que podemos utilizar en nuestro codigo
#import hace referencia a un modulo o archivo que contiene funciones o clases que podemos utilizar en nuestro codigo, pero a diferencia de from, import importa todo el modulo y no solo una parte de el
from triangulo import Triangulo
from circulo import areacirculo
triangulo1=Triangulo(10,5)
print(triangulo1.area())

#importar clases desde python nativo
#import math,re , exceptions, datetime, random, os, sys, json, csv, sqlite3, etc

#from  nombre import nombre_clase, nombre_funcion, etc 

print(areacirculo(5))