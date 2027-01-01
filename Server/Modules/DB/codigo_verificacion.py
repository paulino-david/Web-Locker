from random import randint
from Modules.DB.usuario import update_user
#Crear codigo
def generar_codigo_verf(cursor,conn,usuario):
    codigo = randint(100000,999999)

    cursor.execute("Insert into codigo_verificacion (codigo,idUsuario) select %s,U.id from usuario U where U.usuario=%s",(codigo,usuario))

    conn.commit()

    return codigo


#Verificar codigo
def verificar_codigo(cursor,conn,usuario,codigo):
    cursor.execute("Select CV.id,U.contrasena from codigo_verificacion CV inner join usuario U on U.id=CV.idUsuario where CV.estado_codigo='nuevo' and U.usuario=%s and CV.codigo=%s",(usuario,codigo))

    existe = cursor.fetchall()
    # print(existe)
    confirm = existe[0] if len(existe)>0 else existe

    # print(confirm)

    if confirm:
        update_user(cursor,conn,usuario,{"estado_registro":"completo"})
 
    return confirm


def caducar_codigo(cursor,conn,usuario,code):
    cursor.execute("Update codigo_verificacion set estado_codigo='caducado' where codigo=%s and idUsuario=(select id from usuario where usuario=%s) and estado_codigo='nuevo'",(code,usuario))

    conn.commit()
