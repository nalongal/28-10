#utilizamos numpy para este ejercicio
import numpy as np

#Definimos los parámetros
g = 9.8 #m/s**2
#numero de valores del tiempo
t_start = 0
t_final = float(input("Introduce el t en s:"))
num_points = 10 
t = np.linspace(t_start,t_final, num_points)

#Calculamos la posición vertical
h = 0.5 * g * t**2
print(f"La altura desde la que es lanzada la pelota es de {h} metros")

#calculamos la diferencia de posiciones entre cada ingtervalo
y = np.diff(t)
print(f"La difererncia entre cada intervalo es de {y} metros")

#Calculamos la media de estas diferencias
a = np.mean(y)
print(f"La media de las diferencias es de {a}")





