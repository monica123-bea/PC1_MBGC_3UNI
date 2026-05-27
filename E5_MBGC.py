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

# TUPLA QUE CONTIENE LAS OPCIONES DEL MENU COMO PARES (CODIGO, DESCRIPCION)
menu_soporte =(
    ("1", "Ver tickets abiertos"),
    ("2", "Registrar nuevos tickets"),
    ("3", "Cerrar tickets"),
    ("4", "Salir del sistema")
)
# TITULO DEL SISTEMA
print("\n📋 Menu de soporte Tecnico")

# Mostramos cada opcion usando un ciclo
for codigo, descripcion in menu_soporte:
    print(f"{codigo}, {descripcion}")

# INICIAMOS UN BUCLE PARA QUE EL USUARIO INTERACTUE
while True:
    # SOLICITAMOS UNA OPCION
    opcion = input("Seleccione una opcion (1-4): ")
    # EVALUAMOS CADA OPCION USANDO CONDICIONALES
    if opcion == "1":
        print("📖 Mostrando tickets abiertos...")
    elif opcion == "2":
        print("📝 Iniciando tickets abiertos...")
    elif opcion == "3":
        print("✅ Ticket cerrado correctametne")
    elif opcion == "4":
        print("🙇‍♀️ Saliendo del sistema. ¿Gracias!")
        break # SALIMOS DEL BUCLE
    else:
        print("✖️ Opcion invalida. Intente nuevamente.")