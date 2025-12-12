from usuario import Usuario

usuario =

print("¡Bienvenido al sistema de compras!")

while True:
    print("--- Menú de opciones ---")
    if usuario == None:
        print("1) Iniciar sesion")
        print("2) Crear Cuenta")
        print("3) Salir")
    elif usuario == 1:
        print(" 1) Ver Carrito")
        print("2) Ver productos disponibles")
        print("3) Proceder a comprar")
        print("0) Salir")


    opcion = int(input("Selecciona una opción:"))