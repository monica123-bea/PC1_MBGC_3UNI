# MÓNICA GARCÍA

from colorama import init, Fore, Back, Style

import pyfiglet

titulo = pyfiglet.figlet_format("MONICA")
print(Fore.YELLOW + titulo + Style.RESET_ALL)
# GENERAR EL TEXTO EN FORMA DE ARTE ASCII
titulo = pyfiglet.figlet_format("INTELAF")
print(titulo)
init()
print(Fore.MAGENTA + "")

# TUPLA QUE CONTIENE LOS SALARIOS DE LOS EMPLEADOS
salarios = (5500, 6200, 4800, 7100, 5900)

# INICIALIZAMOS LA SUMA TOTAL
total = 0

# RECORREMOS LA TUPLA Y SUMAMOS CADA SALARIO
for salario in salarios:
    total += salario

# MOSTRAMOS EL TOTAL ACUMULADO
print("\n📃 Total ded salarios a pagar este mes: Q", total)