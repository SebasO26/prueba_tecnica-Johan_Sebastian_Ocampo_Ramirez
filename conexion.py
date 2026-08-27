import mysql.connector

conexion = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Sebas2604.",
    database="prueba"
)

cursor = conexion.cursor()

cursor.execute("Select Empleados.IdEmpleado, Empleados.Nombre, Empleados.Edad, Empleados.Salario, Departamentos.NombreDepartamento, Empleados.FechaIngreso From Empleados Inner Join Departamentos ON Empleados.IdDepartamento=Departamentos.IdDepartamento;")

resultados = cursor.fetchall()

for producto in resultados:
    print(producto)

cursor.close()
conexion.close()