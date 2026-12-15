
#Crear usuario
def add_user(cursor,conn,usuario,contrasena,email):
    
    cursor.execute("Insert into usuario (usuario,contrasena,email) values (%s,%s,%s)",(usuario,contrasena,email))

    conn.commit()
    return "Usuario registrado con exito"


#Leer usuario
def read_user(cursor,usuario,contrasena):

    cursor.execute("Select ID from usuario where usuario=%s and contrasena=%s and estado_registro='completo'",(usuario,contrasena))
    idUsuario = cursor.fetchall()

    return idUsuario

#Verificar usuario
def verify_user(cursor,usuario):

    cursor.execute("Select ID from usuario where usuario=%s and estado_registro='completo'",(usuario,))
    idUsuario = cursor.fetchall()

    print(idUsuario)

    return idUsuario


#Actualizar usuario
def update_user(cursor,conn,usuario,datos:dict):
    claves = list(datos.keys())
    valor = list(datos.values())

    print(claves)
    print(valor)

    for i in range(len(claves)):
        cursor.execute("Update usuario set {}=%s where usuario=%s".format(claves[i]),(valor[i],usuario))

        conn.commit()


#Eliminar usuario
def delete_user(cursor,conn,usuario):
    cursor.execute("Delete from usuario where usuario=%s",(usuario,))
    conn.commit()