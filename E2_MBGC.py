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

# CREAMOS UN TUPLA DE TUPLAS, CASA UNA CON NOMBRE Y PERECIO DE PRODUCTO
productos = (("Audifonos", 59), ("Audifonos_Gamens", 270), ("Impresora_HP", 1198), ("Impresora_Portatil", 2710),
            ("Audifonos_HP", 306), ("Audifonos_Razer", 295), ("Impresora_Multifuncional", 655), ("Impresora_Smart", 1255),
             ("Memoria_Kingston", 125), ("Pedales", 2195))

# MOSTRAMOS TITULO DEL LISTADO
print("\n🖥️ Lista de productos tecnológicos disponibles. ")

# RECORREMOS LA TUPLA PRINCIPAL CON UN CICLO
for producto, precio in productos:
    # IMPRIMIMOS CADA PRODUCTO CN SU PRECIO FORMATEADO
    print(f" {producto}: Q {precio}")