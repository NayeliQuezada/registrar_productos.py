def registrar_productos():
    
    #Programa para registrar, mostrar y buscar productos de una tienda
    
    productos = {} # Crear un diccionario vacío para almacenar los productos

    while True:
        print("\n--- MENÚ DE GESTIÓN DE PRODUCTOS ---")
        print("1. Agregar producto")
        print("2. Mostrar todos los productos")
        print("3. Buscar producto")
        print("4. Salir")

        opcion = input("Seleccione una opción: ")

        if opcion == '1':
            nombre = input("Ingrese el nombre del producto: ")
            # Se convierte el precio a float para permitir decimales
            precio = float(input("Ingrese el precio del producto: "))
            # Se convierte el stock a int porque suele ser un número entero
            stock = int(input("Ingrese el stock del producto: "))
            # Se almacena el producto en el diccionario 'productos'
            # La clave es el nombre del producto, el valor es otro diccionario con su precio y stock
            productos[nombre] = {"precio": precio, "stock": stock}
            print(f"Producto '{nombre}' agregado correctamente.")
        elif opcion == '2':
            if not productos: # Verifica si el diccionario está vacío
                print("No hay productos registrados aún.")
            else:
                print("\n--- LISTA DE PRODUCTOS ---")
                # Itera sobre los elementos del diccionario
                for nombre, detalles in productos.items():
                    print(f"Nombre: {nombre}, Precio: ${detalles['precio']:.2f}, Stock: {detalles['stock']}")
        elif opcion == '3':
            nombre_buscar = input("Ingrese el nombre del producto a buscar: ")
            if nombre_buscar in productos: # Verifica si el producto existe en el diccionario
                detalles = productos[nombre_buscar]
                print(f"\n--- DETALLES DEL PRODUCTO ---")
                print(f"Nombre: {nombre_buscar}, Precio: ${detalles['precio']:.2f}, Stock: {detalles['stock']}")
            else:
                print(f"El producto '{nombre_buscar}' no se encuentra registrado.")
        elif opcion == '4':
            print("Saliendo del programa. ")
            break # Sale del bucle while, terminando el programa
        else:
            print("Opción no válida. Por favor, intente de nuevo.")

# Esta línea llama a la función para que el programa empiece a ejecutarse
registrar_productos()