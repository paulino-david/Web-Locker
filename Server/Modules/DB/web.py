
def subir_web_BBDD(conn,cursor,user,nombre,dominio,alias,email,describcion):

    cursor.execute("Insert into web (Nombre, Dominio, Alias, Email, IDUsuario, Descripcion) select %s,%s,%s,%s,U.id,%s from usuario U where U.usuario=%s",(nombre,dominio,alias,email,describcion,user))
    conn.commit()

    return

def eliminar_web_BBDD(conn,cursor,user,web):
    cursor.execute("Delete W from web W inner join usuario U on U.id = W.IDUsuario where U.usuario=%s and W.nombre=%s",(user,web))
    conn.commit()

    return

def leer_datos_web_BBDD(conn,cursor,user,web):

    cursor.execute("select W.nombre, W.dominio, W.alias, W.email, W.descripcion, W.Fecha_registro from web W inner join usuario U on U.id=W.IDUsuario where U.usuario=%s and W.nombre=%s",(user,web))
    
    datos_web = cursor.fetchone()

    return datos_web

def modificar_web_BBDD(conn,cursor,user,web,datos:dict) -> bool:

    claves = list(datos.keys())
    valor = list(datos.values())

    CAMPOS_PERMITIDOS = ["nombre", "dominio", "alias", "email", "descripcion"]
    

    for i in range(len(claves)):
        if claves[i] not in CAMPOS_PERMITIDOS:
            raise ValueError("Campo no reconocido")
        
        if valor[i]:
            cursor.execute("Update web W inner join usuario U on U.id=W.IDUsuario set W.{}=%s where U.usuario=%s and W.nombre=%s".format(claves[i]),(valor[i],user,web))

    conn.commit()

    return True

    

