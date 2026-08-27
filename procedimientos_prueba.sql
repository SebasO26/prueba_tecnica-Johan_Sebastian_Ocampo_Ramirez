-- Hago uso de la base de datos creada para la prueba técnica
Use Prueba;

-- Para esta primera parte llamo a todas las columnas de la tabla "Empleados" siendo específicos con la tabla, pero en vez de llamar
-- la columna de "IdDepartamento" hago llamada a la columna "NombreDepartamento" de la tabla Departamentos, seguido a esto hago un Join a la 
-- tabla Departamentos y específico que la columna IdDepartamento será tomada desde la tabla Departamentos para poder usar el nombre de los Departamentos
Select Empleados.IdEmpleado, Empleados.Nombre, Empleados.Edad, Empleados.Salario, Departamentos.NombreDepartamento, Empleados.FechaIngreso
From Empleados
Inner Join Departamentos ON Empleados.IdDepartamento=Departamentos.IdDepartamento;

-- Para esta consulta llamo todas las columnas de la tabla empleados, seguido a esto uso una condición para mostrar solamente los empleados
-- con un salario mayor a 2 millones y hago uso de la propiedad order by para organizarlos de manera descendente (mayor a menor)
Select * 
From Empleados
Where Salario > 2000000
order by Salario DESC;

-- Selecciono solamente 2 columnas de la tabla empleados, donde a la columna del salario le saco un promedio para seguido a esto lo agrupo por
-- el IdDepartamento para mostrar el promedio del salario por departamento
Select round(AVG(Salario)) as SalarioPromedio, IdDepartamento
From Empleados
Group by IdDepartamento;

-- En esta consulta llamo solamente 2 columnas de la tabla empleados, a la columna del IdEmpleado le hago un conteo mientras agrupo a los empleados por departamento
Select Count(IdEmpleado) as IdEmpleado, IdDepartamento
from Empleados
group by 2;