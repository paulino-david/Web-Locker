#Añadir una contraseña temporal
def add_passwd_temp(cursor,conn,code,usuario):
    cursor.execute("Insert into contrasena_temporal (contrasena,idUsuario) select %s,id from usuario where usuario=%s",(code,usuario))

    conn.commit()

    return "done"


#Confirma registro de contraseña en la tabla original
def confirmar_registro_passwd(cursor,conn,usuario):
    cursor.execute("Update contrasena_temporal set estado = 'registrado' where idUsuario=(select id from usuario where usuario=%s) and estado='no-registrado'",(usuario,))

    conn.commit()

    cursor.execute("select contrasena from contrasena_temporal where idusuario=(select id from usuario where usuario=%s)",(usuario,))

    passwd = cursor.fetchall()
    print(passwd[len(passwd)-1])
    return passwd[len(passwd)-1][0]