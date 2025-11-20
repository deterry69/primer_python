import math


print("Hola mundo")

def saludar(nombre):
    print(f"Hola {nombre}")

saludar("Diego")
saludar("Melisa")
saludar("Daniel")


def sumar(a,b):
    return a+b
print(sumar(5,5))

def celsiusAFarenheit(celsius):
    return ((celsius * 9) / 5) + 32
print(celsiusAFarenheit(5))

def areaCirculo(radius):
    return math.pi * radius * radius
print(areaCirculo(5))

def media(a,b,c):
    return (a+b+c)/3
print(media(4,5,6))

def concatenar(a,b, c):
    return a+b+c
print(concatenar("Hola ","buenas", " tardes "))

def nombreCompleto(a, b,  c):
    return a+b+c
print (nombreCompleto("Alfonso"," de Terry ","Pérez"))

def edadActual(anyoNacimiento):
    año_actual = 2025
    return año_actual - anyoNacimiento
print(edadActual(2006))


def presentacion(a, b, c, anyoNacimiento):
    anyoActual = 2025
    edad = anyoActual - anyoNacimiento
    print(f"Hola, soy {a} {b} {c} y tengo {edad} años")
presentacion("Alfonso", "García", "López", 2006)


def binarioADecimal(numero):
    decimal = 0
    potencia = 0

    for digito in reversed(str(numero)):
        decimal += int(digito) * (2 ** potencia)
        potencia += 1
    return decimal
print(binarioADecimal("0101"))

def octalADecimal(numero):
    decimal = 0
    potencia = 0
    for digito in reversed(str(numero)):
        decimal += int(digito) * (8 ** potencia)
        potencia += 1
    return decimal
print(octalADecimal("17"))

