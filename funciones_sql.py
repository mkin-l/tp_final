from conexion import conectar

def registrar_producto(nombre,descripcion,categoria,cantidad,precio):
    try:
        conexion = conectar()
        cursor = conexion.cursor()
        
        cursor.execute("""
            INSERT INTO productos (nombre,descripcion,categoria,cantidad,precio)
            VALUES (?,?,?,?,?)               
        """,(nombre,descripcion,categoria,cantidad,precio))
        
        conexion.commit()
        return cursor.rowcount > 0
    except Exception as error:
        print(f"Error al registrar el producto: {error}")
        return False
    finally:
        conexion.close()

#----------------------------------------------------------------
def obtener_productos():
    try:
        conexion = conectar()
        cursor = conexion.cursor()
        
        cursor.execute("SELECT * from productos")
        return cursor.fetchall()
    except Exception as error:
        print(f"Error al obtener los productos: {error}")
        return []
    finally:
        conexion.close()

def obtener_producto_por_id(id):
    try:
        conexion = conectar()
        cursor = conexion.cursor()
        
        cursor.execute("SELECT * FROM productos WHERE id = ?",(id,))
        return cursor.fetchone()
    except Exception as error:
        print(f"Error al buscar el producto: {error}")
        return None
    finally:
        conexion.close() 

#----------------------------------------------------------------
def actualizar_nombre(id,nombre_nuevo):
    try:
        conexion = conectar()
        cursor = conexion.cursor()
        
        cursor.execute("""
            UPDATE productos
            SET nombre = ?
            WHERE id = ?                            
        """,(nombre_nuevo,id))
        
        conexion.commit()
    except Exception as error:
        print(f"Error al actulizar el producto: {error}")
    finally:
        conexion.close()

def actualizar_descripcion(id,descripcion_nueva):
    try:
        conexion = conectar()
        cursor = conexion.cursor()
        
        cursor.execute("""
            UPDATE productos
            SET descripcion = ?
            WHERE id = ?                            
        """,(descripcion_nueva,id))
        
        conexion.commit()
    except Exception as error:
        print(f"Error al actulizar el producto: {error}")
    finally:
        conexion.close()

def actualizar_categoria(id,categoria_nueva):
    try:
        conexion = conectar()
        cursor = conexion.cursor()
        
        cursor.execute("""
            UPDATE productos
            SET categoria = ?
            WHERE id = ?                            
        """,(categoria_nueva,id))
        
        conexion.commit()
    except Exception as error:
        print(f"Error al actulizar el producto: {error}")
    finally:
        conexion.close()

def actualizar_cantidad(id,cantidad_nueva):
    try:
        conexion = conectar()
        cursor = conexion.cursor()
        
        cursor.execute("""
            UPDATE productos
            SET cantidad = ?
            WHERE id = ?                            
        """,(cantidad_nueva,id))
        
        conexion.commit()
    except Exception as error:
        print(f"Error al actulizar el producto: {error}")
    finally:
        conexion.close()

def actualizar_precio(id,precio_nuevo):
    try:
        conexion = conectar()
        cursor = conexion.cursor()

        cursor.execute("""
            UPDATE productos
            SET precio = ?
            WHERE id = ?                            
        """,(precio_nuevo,id))
        conexion.commit()
    except Exception as error:
        print(f"Error, no se puede actualizar {error}")
    finally:
        conexion.close()
#----------------------------------------------------------------
def eliminar_producto(id):
    try:
        conexion = conectar()
        cursor = conexion.cursor()

        cursor.execute("""
        DELETE FROM productos 
        WHERE id = ?
    """,(id,))
        conexion.commit()
    except Exception as error:
        print(f"Error al eliminar el producto: {error}")
    finally:
        conexion.close()

#----------------------------------------------------------------
def stock_minimo(minimo):
    try:
        conexion = conectar()
        cursor = conexion. cursor()

        cursor.execute("""
            SELECT * FROM productos
            WHERE cantidad <= ?
        """,(minimo,))
        return cursor.fetchall()
    except Exception as error:
        print("Error generando el reporte de stock minimo")
    finally:
        conexion.close
