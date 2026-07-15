import matplotlib.pyplot as plt
import numpy as np

print("TP Newton + Secante\n")

ep = 0.0001
print("Epsilon = ", ep)

print("Puntos en los ejes")
x0 = 3
print("X0 = ", x0)
x1 = 0
print("X1 = ", x1)

n = 0
print("Numero de iteraciones = ", n)
dif = 100
print("Diferencial = ", dif)



print("Se ingresa la funcion f(x) = x^3+x+3")
def f(x):
    
    return x**3+4*x**2-10

print(f(x0))


print("Se hace la derivada f'(x) = 3x^2+1")
def f1(x):
    
    return 3*x**2+8*x

print(f1(x0))

print("Funcion del Metodo de Newton")
def newton(x):
    
     return x - f(x)/f1(x)


print("Funcion del método de la secante")
def secante(x0, x1):
    

    if(f(x0) * f(x1) >= 0):
        print('El método de la secante no se puede aplicar f(x0) por f(x1) es menor a 0')
        print("------------------------")
        
    
    else:
        print("Se calcula el Metodo secante\n")
        c = x1 - f(x1)*(x0 - x1)/(f(x0) - f(x1))
        
        if (f(c) == 0):
            print("c es igual a 0")
            return c
        
        elif(f(x1) * f(c) < 0):
            print("c por f(x1) es negativo\n")
            x0 = c
            return x0
        
        else:
            print("c por f(x1) es positivo\n")
            x1 = c
            return x1


print("Para el grafico: Tomamos un rango de [-15,15] en ambos ejes\n")
cordx = np.arange(-15, 15,0.01)

print("Se grafica f(x) y f'(x) con las x en el rango mencionado\n ")
plt.plot(cordx, [f(i) for i in cordx])
plt.plot(cordx, [f1(i) for i in cordx])
print("Color: f(x) es la funcion azul y la naranja la derivada\n")
plt.axhline(0, color="black")
plt.axvline(0, color="black")

print("Se Limitar los valores de los ejes\n")
plt.xlim(-15, 15)
plt.ylim(-15, 15)
print("Guarda el grafico en un archivo aparte\n")
plt.savefig("output.png")
print("Muestra el grafico\n")
plt.show()

print("En este ciclo se ejecuctan las funciones con los metodos secante y newton\n Si n es impar usa el metodo de Newton, si es par usa metodo secante\n")
print("Si el diferencial es menor al epsilon, se detiene el ciclo\n")
while (dif > ep):

    if(n % 2 == 0):
        print("Metodo de Newton\n")
        x0 = newton(x0)
        print("Se calcular un nuevo diferencial en cada vuelta, esto limita cuantas veces se hacen la iteraciones")
        dif = np.abs(x0 - newton(x0))
        
        n += 1
       
    else:
       print("Metodo Secante\n")
       x0 = secante(x1,x0)
       dif = dif/n
      
       n += 1

    resta = x1-x0  
    print("Calculo el error\n")
    error = np.log2(np.abs(resta)/ep)
    print("------------------------")
    
    print("Imprimiendo los resultados de la iteracion nº", n)
    print("Error: ", error.round(3))
    print("Xn: ", np.round(x0, 3))
    print("Diferencial: ", dif.round(5))
    print("---------------------\n")


print("\nLa raiz aproximada es: ",np.round(x0, 3) ,"con un error de: ", error.round(3))


