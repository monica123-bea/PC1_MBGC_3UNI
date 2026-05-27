# Mónica García

from colorama import init, Fore, Back, Style

import pyfiglet

titulo = pyfiglet.figlet_format("MONICA")
print(Fore.YELLOW + titulo + Style.RESET_ALL)
# GENERAR EL TEXTO EN FORMA DE ARTE ASCII
titulo = pyfiglet.figlet_format("INTELAF")
print(titulo)
init()
print(Fore.MAGENTA + "")

# DEFINIMOS TUPLAS CON LOS NOMBRES DE EMPLEADOS PRESENTES POR DÍA
lunes = ("Eddy", "Camila", "Mario")
martes = ("Eddy", "Carmen", "Camila")
miercoles = ("Mario", "Camila", "Monica")
jueves = ("Eddy", "Mario", "Carmen")
viernes = ("Camila", "Monica", "Carmen")

# SOLICITAMSO AL USUARIO EL NOMBRE DEL EMPLEADO A REVISAR
nombre = input("\n📠 Ingrese el nombre del empleado para revisar su asistencia: ")

# INICIALIZAMOS EL CONTADOR DE DIAS PRESENTES
presente = 0

# VERIFICAMOS SI EL EMPLEADO ESTUVO PRESENTE CADA DIA
if nombre in lunes:
    presente += 1
if nombre in martes:
    presente += 1
if nombre in miercoles:
    presente += 1
if nombre in jueves:
    presente += 1
if nombre in viernes:
    presente += 1

# MOSTRAMOS CUANTOS DIAS AISSTIO EL EMPLEADO
print(f"📝 {nombre} asistio {presente} dias esta semana")