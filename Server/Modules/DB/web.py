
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

    CAMPOS_PERMITIDOS = ["nombre", "dominio", "alias", "email", "descripcion"]
    
    for clave, valor in datos.items():

        if clave not in CAMPOS_PERMITIDOS:
            raise ValueError("Campo no reconocido")

        if valor:

            if clave == "nombre":

                cursor.execute("Update web W inner join usuario U on U.id=W.IDUsuario set W.{}=%s where U.usuario=%s and W.nombre=%s".format(clave),(valor,user,web))

            else:
                if datos["nombre"]:
            
                    cursor.execute("Update web W inner join usuario U on U.id=W.IDUsuario set W.{}=%s where U.usuario=%s and W.nombre=%s".format(clave),(valor,user,datos["nombre"]))

                else:
                    cursor.execute("Update web W inner join usuario U on U.id=W.IDUsuario set W.{}=%s where U.usuario=%s and W.nombre=%s".format(clave),(valor,user,web))

            conn.commit()

    return True

def buscar_web_BBDD(conn,cursor,user,web):

    cursor.execute("select W.nombre,W.estado_web from web W inner join usuario U on U.id=W.idUsuario where U.usuario=%s and W.nombre like %s",(user,"%{web}%".format(web=web)))

    webs = cursor.fetchall()
    return [{"web":w,"estado":e} for w,e in webs]


