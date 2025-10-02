import math
import matplotlib 
import matplotlib.pyplot as mp
import numpy



def spherical(x,y):
    funcion = x**2 + y**2
    return funcion

def quadric(x,y):
    sum = 0
    a = len(x)
    for i in range(a):
        sum = sum + (x+y)**2
    return sum


def ackley(x,y):

    funcion= -20*numpy.exp(-0.2*numpy.sqrt((1/2)*(x**2+y**2)))-numpy.exp((1/2)*(numpy.cos(2*numpy.pi*x)+numpy.cos(2*numpy.pi*y)))+20+numpy.exp(1)
    return funcion


def bohachevsky(x,y):
    funcion = (x**2) + (2*(y**2))- (0.3*numpy.cos(3*math.pi*x))-(.4*numpy.cos(4*math.pi*y))+0.7
    return funcion


def colville(x,y):
    funcion =  100*(y- (x**2)) + ((1-x)**2) + (90*((x-(x**2))**2)) +((1-x)**2)+ (10.1*(((y-1)**2)+(x-1)**2))+ (19.8*(y-1)*(x-1))
    return funcion



def eamson(x,y):
    funcion = - numpy.cos(x)*numpy.cos(y)*numpy.exp(-(x-math.pi)**2 - (y-math.pi)**2)
    return funcion


def griewank(x,y):
    suma = x**2 + y**2
    multip = numpy.cos(x/numpy.sqrt(2)) * numpy.cos(y/numpy.sqrt(2))

    funcion = (suma/4000)-multip + 1
    return funcion


def hyperellipsoid(x,y):
    funcion = (((x**2)*4)+ ((y**2)*4))
    return funcion


def rastring(x,y):
    funcion = (x**2-10*(numpy.cos(2*numpy.pi*x))+10) +((y**2)-10*(numpy.cos(2*numpy.pi*y))+10) 
    return funcion

def rosenbrock(x,y):
    funcion = 100* (y-(x**2))**2 + (1-x)**2
    return funcion


def schwefel(x,y):
    suma = x*numpy.sin(numpy.sqrt(numpy.absolute(x))) + y*numpy.sin(numpy.sqrt(numpy.absolute(y)))
    funcion = suma+418.9828*2
    return funcion




def funciones_graficas(funcion):
    x = 0
    y =0

    match funcion:
        case '1':
            x = numpy.linspace(-100,100)
            y = numpy.linspace(-100,100)
            X,Y = numpy.meshgrid(x,y)
            Z = spherical(X,Y)
          

        case '2':
            x = numpy.arange(-100,100,1)
            y = numpy.arange(-100,100,1)
            X,Y = numpy.meshgrid(x,y)
            Z = quadric(X,Y)
        
        case '3':
            x = numpy.arange(-30,30,.5)
            y = numpy.arange(-30,30,.5)
            X,Y = numpy.meshgrid(x,y)
            Z = ackley(X,Y)
        case '4':
            x = numpy.arange(-50,50,1)
            y = numpy.arange(-50,50,1)
            X,Y = numpy.meshgrid(x,y)
            Z = bohachevsky(X,Y)
        case '5':
            x = numpy.arange(-10,10,1)
            y = numpy.arange(-10,10,1)
            X,Y = numpy.meshgrid(x,y)
            Z = colville(X,Y)   
        case '6':
            x = numpy.arange(-100,100,1)
            y = numpy.arange(-100,100,1)
            X,Y = numpy.meshgrid(x,y)
            Z = eamson(X,Y)
        case '7':
            x = numpy.arange(-600,600,1)
            y = numpy.arange(-600,600,1)
            X,Y = numpy.meshgrid(x,y)
            Z = griewank(X,Y)
        case '8':
            x = numpy.arange(-1,1,0.01)
            y = numpy.arange(-1,1,0.01)
            X,Y = numpy.meshgrid(x,y)
            Z = hyperellipsoid(X,Y)
        
        case '9':
            x = numpy.arange(-5.12,5.12,0.01)
            y = numpy.arange(-5.12,5.12,0.01)
            X,Y = numpy.meshgrid(x,y)
            Z = rastring(X,Y)
        case '10':
            x = numpy.arange(-2.048,2.048,0.01)
            y = numpy.arange(-2.048,2.048,0.01)
            X,Y = numpy.meshgrid(x,y)
            Z = rosenbrock(X,Y)
        case '11':
            x = numpy.arange(-500,500,.5)
            y = numpy.arange(-500,500,.5)
            X,Y = numpy.meshgrid(x,y)
            Z = schwefel(X,Y)




    fig = mp.figure()
    ax1 = mp.axes(projection='3d')
    ax1.contour3D(X,Y,Z,50, cmap='binary')

    mp.plot(0,0,0,marker ="x",color = 'b')
    mp.show()

funciones_graficas('11')#1- spherical, 2- quadric, 3- ackley, 4- bohachevsky, 5- Colville, 6- Easom, 7- Griewank, 8- Hyperellipsoid, 9- Rastrigin, 10- Rosenbronk, 11- Schwefel















9,11,3
