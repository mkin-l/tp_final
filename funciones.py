import funciones_sql

def agregar():
        # Ingresar nombre    
    nombre = input("Ingrese el nombre del producto: ").lower().strip()
    while nombre == "":
        print("El nombre no puede estar vacio")
        nombre = input("Ingrese el nombre del producto: ").lower().strip()

    # Ingresar descripcion
    descripcion = input("Ingrese la descripcion del producto: ").lower().strip()
    
    # Ingresar categoria
    categoria = input("Ingrese la categoria del producto: ").lower().strip()
    while categoria == "":
        print("El categoria no puede estar vacio")
        categoria = input("Ingrese el categoria del producto: ").lower().strip()
    
    # Ingresar cantidad
    while True:
        try:
            cantidad = int(input("Ingrese el stock del producto: "))
            
            if cantidad < 0:
                print("El valor ingresado no puede ser negativo.")
                continue
            else:
                break
        except ValueError:
            print("El valor ingresado debe ser un numero entero")
    # Ingresar precio
    while True:
        try:
            precio = int(input("Ingrese el precio del producto: "))
            
            if precio <= 0:
                print("El precio debe ser mayor a cero")
                continue
            
            break
        except ValueError:
            print("Error: Ingrese un numero entero")
    
    funciones_sql.registrar_producto(nombre,descripcion,categoria,cantidad,precio)
    
    print(f"El producto {nombre} ha sido agregado correctamente.")
#-------------------------------------------------------------
def mostrar(lista):
    if len(lista) == 0:
        print("No hay productos registrados.")
    else:
        print("-- PRODUCTOS --")

        for indice in range(len(lista)):
            producto = lista[indice]

            print(f"ID: {producto[0]}. Nombre: {producto[1]}")
            print(f"   Descripcion: {producto[2]}")
            print(f"   Categoria: {producto[3]}")
            print(f"   Cantidad: {producto[4]}")
            print(f"   Precio: {producto[5]}")
            print("\n")
    
def mostrar_productos():
    lista_productos= funciones_sql.obtener_productos()
    mostrar(lista_productos)
#-------------------------------------------------------------
def buscar():
    try:
        id = int(input("Ingrese el id del producto: "))
        producto = funciones_sql.obtener_producto_por_id(id)
        
        if producto:
            mostrar([producto])
            return producto
        else:
            print("El producto no existe")
            return None
    except ValueError:
        print("Error: el ID debe ser un numero entero")
#-------------------------------------------------------------
        
def actualizar():
    producto = buscar()
    if producto:
        print("---Campos a actualizar---".upper())
        print("1. Actualizar nombre")
        print("2. Actualizar descripcion")
        print("3. Actualizar categoria")
        print("4. Actualizar cantidad")
        print("5. Actualizar precio")

        opcion = input("Elegir el campo que quiere actualizar: ")

        match opcion:
            case "1":
                # nombre
                nombre = input("Ingrese el nuevo nombre del producto: ").lower().strip()
                while nombre == "":
                    print("El nombre no puede estar vacio")
                    nombre = input("Ingrese el nombre del producto: ").lower().strip()
                
                funciones_sql.actualizar_nombre(producto[0],nombre)
                print("El nombre del producto ha sido actualizado")
            
            case "2":
                # descripcion
                descripcion = input("Ingrese la descripcion del producto: ").lower().strip()
                funciones_sql.actualizar_descripcion(producto[0],descripcion)  
                print("La descripcion del producto ha sido actualizada")
            
            case "3":
                # actualizar categoria
                categoria = input("Ingrese la categoria del producto: ").lower().strip()
                while categoria == "":
                    print("El categoria no puede estar vacio")
                    categoria = input("Ingrese el categoria del producto: ").lower().strip()
                
                funciones_sql.actualizar_categoria(producto[0],categoria)
                print("La categoria del producto ha sido actualizada")

            case "4":
                #cantidad
                while True:
                    try:
                        cantidad = int(input("Ingrese el stock del producto: "))
                        
                        if cantidad < 0:
                            print("El valor ingresado no puede ser negativo.")
                            continue
                        else:
                            break
                    except ValueError:
                        print("El valor ingresado debe ser un numero entero")
                    
                funciones_sql.actualizar_cantidad(producto[0],cantidad)
                print("La cantidad del producto ha sido actualizada")

            case "5":
                # precio
                while True:
                    try:
                        precio = int(input("Ingrese el precio del producto: "))
                        
                        if precio <= 0:
                            print("El precio debe ser mayor a cero")
                            continue
                        
                        break
                    except ValueError:
                        print("Error: debe ingresar un numero entero")
                        
                funciones_sql.actualizar_precio(producto[0],precio)
                print("El precio del producto ha sido actualizado")
                
            case _:
                print("La opcion ingresada no es valida")

#------------------------------------------------------------------
    
def eliminar():
    try:
        id = int(input("Ingrese el ID de el producto que quiere eliminar "))
        producto = funciones_sql.obtener_producto_por_id(id)
        
        if not producto:
            print("El producto no existe.")
            return

        funciones_sql.eliminar_producto(id)
        print(f"El producto {producto[1]} se elimino correctamente")

    except Exception as error:
        print("Error: No se pudo eliminar el producto,  el ID debe ser un numero entero, menor a 0")
#-----------------------------------------------------------------
def stock_minimo():
    try: 
        minimo = int(input("Ingrese la cantidad determinada: "))
        producto = funciones_sql.stock_minimo(minimo)
        if not producto:
            print(f"No hay productos con esta cantidad minima")
        else:
            mostrar(producto)
    except ValueError:
        print("La cantidad no puede ser menor a 0 y debe ser entero ")
