

def ruta_relacional(datos):

    for dato in datos:
        if "./" in dato or "/" in dato:
            return True

    return False