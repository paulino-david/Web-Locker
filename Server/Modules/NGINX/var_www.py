import subprocess,os,zipfile

def user_dir_www(user):
    subprocess.run(["sudo","mkdir","/var/www/{}".format(user)],check=True)
    subprocess.run(["sudo","chown","{}:{}".format(user,user),"/var/www/{}".format(user)],check=True)


def subir_web(request,user):
    RUTA = "/var/www/{}/".format(user)

    zip = request.files["zip"]
    nombre = request.form["nombre"]
    dominio = request.form["dominio"]
    alias = request.form["alias"]
    email = request.form["email"]
    descripcion = request.form["descripcion"]

    ruta_web_zip= os.path.join(RUTA,"{}.zip".format(nombre))
    zip.save(ruta_web_zip)
    # subprocess.run(["scp","-r","{}".format(web),"{}@web-locker:/var/www/{}/".format(user,user)],check=True)

    if not zipfile.is_zipfile(ruta_web_zip):

        os.remove(ruta_web_zip)
        return False

    else:
        
        subprocess.run(["unzip",ruta_web_zip,"-d",])
    return True

