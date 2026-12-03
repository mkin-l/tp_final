import funciones
from conexion import crear_tabla
from conexion import valores_de_prueba

crear_tabla()
valores_de_prueba()

while True:
    print("----SISTEMA DE GESTION DE PRODUCTOS----")
    print("1. Agregar producto")
    print("2. Mostrar producto")
    print("3. Buscar producto")
    print("4. Actualizar producto")
    print("5. Eliminar producto")
    print("6. Reporte de stock minimo")
    print("7. Salir")
    
    opcion = input("Seleccione una opcion: ").strip()
    
    match opcion:
        
        case "1":
            # Agregar productos 
            funciones.agregar()        
            print("------------------------")
        
        case "2":
            # Mostrar productos
            funciones.mostrar_productos()
            print("------------------------")
        
        case "3":
            # Busqueda de productos por ID
            funciones.buscar()
            print("------------------------")
        case "4":
            # Actualizar producto
            funciones.actualizar()
            print("------------------------")
        case "5":
            # Eliminar
            funciones.eliminar()  
            print("------------------------")
        case "6":
            # Reporte de stock minimo 
            funciones.stock_minimo()
            print("------------------------")

        case "7":
            # Salir
            print("Saliendo...")
            break
            
        case _:
            print("Opcion invalida, intente de nuevo")
            print("------------------------")
            continue
