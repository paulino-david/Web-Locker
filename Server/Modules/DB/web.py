
def subir_web_BBDD(conn,cursor,user,nombre,dominio,alias,email,describcion):

    cursor.execute("Insert into web (Nombre, Dominio, Alias, Email, IDUsuario, Descripcion) select %s,%s,%s,%s,U.id,%s, from usuario U where U.usuario=%s",(nombre,dominio,alias,email,describcion,user))
    conn.commit()

    return

def eliminar_web_BBDD(conn,cursor,user,nombre):
    cursor.execute("Delete from web W inner join usuario U on U.id = W.IDUsuario wehre U.usuario=%s and W.nombre=%s",(user,nombre))
    conn.commit()

    return