#instalo mediante pip la libreria pandas y la importo, además le pongo un apodo para no tener que escribir el nombre completo cada vez que la use.
import pandas as pd

#Uso la propiedad read_csv de pandas para leer el archivo csv y guardarlo en la variable empleados.
empleados = pd.read_csv('Datos_Empleados.csv')

#Creo una variable pata guardar la cantidad de empleados que están registrados en el archivo csv, usando la propiedad len() propia de Python.
cantidad_empleados = len(empleados)

#Uso la propiedad mean() de pandas para calcular el promedio salarial de los empleados, y la guardo en la variable promedio_salario.
promedio_salario = empleados['Salario'].mean()

#Uso la propiedad groupby() de pandas para agrupar los empleados por área y luego calculo el promedio salarial de cada área usando la propiedad mean(), y lo guardo 
#en la variable promedio_salario_area. Además, uso la propiedad round() para redondear el promedio a un decimal.
promedio_salario_area = empleados.groupby('Departamento')['Salario'].mean().round(1)

#Hago un filtro para obtener los empleados que tienen un salario superior a 2000000 y lo guardo en la variable salario_2m, este filtro lo hago trayendo la información del CSV
#almacenada en la variable empleados, además accedo a la columna 'Salario' y uso el operador > para filtrar los empleados que cumplen con la condición.
salario_2m = empleados[empleados['Salario'] > 2000000]

#Imprimo en pantalla la cantidad de empleados, el promedio salarial de los empleados, el promedio salarial por área y los empleados con un salario superior a 2000000.
print(f"La cantidad de empleados es: {cantidad_empleados}\n")
print(f"El promedio salarial de los empleados es: {promedio_salario}\n")
print(f"El promedio salarial por área es: \n{promedio_salario_area}\n")
print(f"Los empleados con un salario superior a 2000000 son: \n{salario_2m}")