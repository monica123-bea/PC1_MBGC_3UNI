# MÓNICA GARCÍA
# TUPLAS EN PYTHON

from colorama import init, Fore, Back, Style

import pyfiglet

titulo = pyfiglet.figlet_format("MONICA")
print(Fore.YELLOW + titulo + Style.RESET_ALL)
init()
print(Fore.MAGENTA + "")

# CREAMOS UNA TUPLA CON LOS NOMBRES DE EMPLEADOS AUTORIZADOS
empleados_autorizados = ("Monica", "Carmen", "Andersson", "Camila", "Mario",
                         "Dulce", "Eddy", "Hector", "Byron", "Cristian")

# MENSAJE DE BIENVENIDA AL SISTEMA
print("🔓 Verificación de acceso al sistema")

# SOLICITAMOS EL NOMBRE DEL USUARIO
nombre = input("Ingrese su nombre: ")

# VERIFICAMOS SI EL NOMBRE ESTA DENTRO DE LA TUPLA
if nombre in empleados_autorizados:
    # SI ESTA, DAMOS ACCESO
    print(f" 🔑 Acceso concedido a {nombre}")
else:
    # SI NO ESTA, DENEGAMOS ACCESO
    print(" 🔏 Acceso denegado. Usuario no autorizado")