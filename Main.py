from triangulo import Triangulo
from circulo import areacirculo

def main():
    triangulo1 = Triangulo(5, 10)
    area_triangulo = triangulo1.area()
    print(f"El area del triangulo es: {area_triangulo}")

    radio = 3
    area_circulo = areacirculo(radio)
    print(f"El area del circulo con radio {radio} es: {area_circulo}")
main()