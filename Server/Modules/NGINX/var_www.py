import subprocess

def user_dir_www(user):
    subprocess.run(["sudo","mkdir","/var/www/{}".format(user)],check=True)
    subprocess.run(["sudo","chown","{}:{}".format(user,user),"/var/www/{}".format(user)],check=True)


def subir_web(web,user):
    subprocess.run(["scp","-r","{}".format(web),"{}@web-locker:/var/www/{}/".format(user,user)],check=True)


