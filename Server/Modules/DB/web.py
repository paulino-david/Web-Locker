
def subir_web_BBDD(conn,cursor,user,nombre,dominio,alias,email,describcion):

    cursor.execute("Insert into web (Nombre, Dominio, Alias, Email, IDUsuario, Descripcion) select %s,%s,%s,%s,U.id,%s from usuario U where U.usuario=%s",(nombre,dominio,alias,email,describcion,user))
    conn.commit()

    return

def eliminar_web_BBDD(conn,cursor,user,web):
    cursor.execute("Delete W from web W inner join usuario U on U.id = W.IDUsuario where U.usuario=%s and W.nombre=%s",(user,web))
    conn.commit()

    return

def modificar_web_BBDD(conn,cursor,user,datos:dict) -> bool:

    claves = list(datos.keys())
    valor = list(datos.values())

    for i in range(len(claves)):
        
        if valor[i]:
            cursor.execute("Update web set {}=%s where usuario=%s".format(claves[i]),(valor[i],user))

            conn.commit()

    

