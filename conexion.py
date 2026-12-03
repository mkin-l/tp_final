import sqlite3

def conectar():
    #establecemos la conexion con la base de datos
    conexion = sqlite3.connect("inventario.db")  
    return conexion

def crear_tabla():
    try:
        conexion = conectar()
        cursor = conexion.cursor()
        
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS productos (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nombre TEXT NOT NULL,
                descripcion TEXT,
                categoria TEXT,
                cantidad INTEGER NOT NULL,
                precio INTEGER NOT NULL
            )                           
        """)
        
        conexion.commit()
        print("Tabla de productos creada correctamente")
    except sqlite3.Error as error:
        print(f"Error al crear la tabla: {error}")
    finally:
        conexion.close()

#def valores_de_prueba():
#    conexion = conectar()
#    cursor = conexion.cursor()
#
#    cursor.execute("""
#    INSERT INTO productos (nombre, descripcion, categoria, cantidad, precio)
#    SELECT ?, ?, ?, ?, ?
#    WHERE NOT EXISTS (
#        SELECT 1 FROM productos WHERE nombre = ?
#    )
#    """, ("pan", "lactal", "panaderia", 150, 1500))
#
#    conexion.commit()
#    conexion.close()

def valores_de_prueba():
    conexion = conectar()
    cursor = conexion.cursor()

    productos = [
        ("manzana", "manzana roja", "fruta", 80, 2000),
        ("pan", "lactal", "panaderia", 150, 1500),
        ("leche", "entera", "lacteos", 50, 1200)
    ]

    for producto in productos:
        cursor.execute("""
        INSERT INTO productos (nombre, descripcion, categoria, cantidad, precio)
        SELECT ?, ?, ?, ?, ?
        WHERE NOT EXISTS (
            SELECT 1 FROM productos WHERE nombre = ?
        )
        """, (*producto, producto[0]))

    conexion.commit()
    conexion.close()