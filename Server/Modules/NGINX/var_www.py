import subprocess,os,zipfile
from Modules.Functions.control_rutas import ruta_relacional
from Modules.DB.web import subir_web_BBDD,eliminar_web_BBDD

def user_dir_www(user):
    subprocess.run(["sudo","mkdir","/var/www/{}".format(user)],check=True)
    subprocess.run(["sudo","chown","{}:{}".format(user,user),"/var/www/{}".format(user)],check=True)

def subir_web(conn,cursor,request,user):
    RUTA = "/var/www/{}/".format(user)

    zip = request.files["zip"]
    nombre = request.form["nombre"]
    alias = request.form["alias"]
    dominio = request.form["dominio"]
    email = request.form["email"]
    descripcion = request.form["descripcion"]

    webs = [web["web"] for web in leer_webs(user)]

    if not list(filter(lambda web: web.lower()==dominio.lower(),webs)):
        print(list(filter(lambda web: web.lower()==dominio.lower(),webs)))

        if ruta_relacional([user,nombre,dominio,alias,email,descripcion]):
            raise PermissionError("Datos no validos")

        #Crea el zip
        ruta_web_zip= os.path.join(RUTA,"{}.zip".format(nombre))
        zip.save(ruta_web_zip)

        if not zipfile.is_zipfile(ruta_web_zip):

            #Elinina al zip si descubre que el paquete enviado no es un zip
            os.remove(ruta_web_zip)
            raise ValueError("Fallo de documento")

        else:

            #Crea la carpeta origna de la web y le da pertenencia al usuario
            ruta_web_original= os.path.join(RUTA)

            with zipfile.ZipFile(ruta_web_zip) as z:

                nombre_file_en_zip = z.namelist()[0].split("/",1)[0]
    
            # Traslada el contenido del zip a la carpeta ./
            subprocess.run(["unzip",ruta_web_zip,"-d",ruta_web_original], check=True)

            #Renombrar el fichero
            nuevo_renombre = os.path.join(ruta_web_original,nombre)
            if not os.path.exists(nuevo_renombre):
                subprocess.run(["mv",os.path.join(ruta_web_original,nombre_file_en_zip),nuevo_renombre], check=True)

            #Hacerle propietario de la carpeta al usuario
            subprocess.run(["chown","{}:{}".format(user,user),nuevo_renombre],check=True)

            #Ajustar los permisos
            subprocess.run(["chmod","755",nuevo_renombre],check=True)
            subprocess.run(["find",nuevo_renombre,"-type","d","-exec","chmod","755","{}", "+"],check=True)
            subprocess.run(["find",nuevo_renombre,"-type","f","-exec","chmod","644","{}", "+"],check=True)


            #Elimina al zip despues de todo
            os.remove(ruta_web_zip)

            #Subir en la base de datos
            subir_web_BBDD(conn,cursor,user,nombre,dominio,alias,email,descripcion)

        return nombre,dominio

    raise FileExistsError("Ya existe esta web")

def leer_webs(user):

    user_webs = subprocess.run(["ls","/var/www/{}".format(user)],check=True,capture_output=True,text=True)
    webs = user_webs.stdout.split("\n")

    webs_enabled = subprocess.run(["ls","/etc/nginx/sites-enabled/".format(user)],check=True,capture_output=True,text=True)
    enabled = webs_enabled.stdout.split("\n")

    return [{"web": web,"estado": True if web in enabled else False} for web in webs[:len(webs)-1]]

def modificar_web(user,nombre_web,datos):

    webs = [web["web"] for web in leer_webs(user)]

    if not list(filter(lambda web: web.lower()==datos["nombre"].lower(),webs)):

        #ELIMINAR LOS ENLACES Y AVAILABLE

        #Desenlazar del enabled
        subprocess.run(["unlink","/etc/nginx/sites-enabled/{web}".format(web=nombre_web)])

        #Eliminar el available
        subprocess.run(["rm","-rf","/etc/nginx/sites-available/{web}".format(web=nombre_web)])

        #CREAR UNOS NUEVOS Y CAMBIAR EL NOMBRE DE LA WEB

        #Cambiar el nombre de la web en /var/www
        subprocess.run(["mv","/var/www/{user}/{web}".format(user=user,web=nombre_web),"/var/www/{user}/{web}".format(user=user,web=datos["nombre"])])

        return True

    else:

        raise FileExistsError("Nombre de ya usado")

def eliminar_web(conn,cursor,user,web):

    try:
        #Desenlazar
        subprocess.run(["unlink","/etc/nginx/sites-enabled/{web}".format(web=web)])

        #Eliminar el available
        subprocess.run(["rm","-rf","/etc/nginx/sites-available/{web}".format(web=web)])

        #Eliminar la carpeta de la web
        subprocess.run(["rm","-rf","/var/www/{user}/{web}".format(user=user,web=web)])

        #Eliminar en la base de datos
        eliminar_web_BBDD(conn,cursor,user,web)
        return True

    except:
        return "Error"


