import subprocess

#User
def user_add(user,passwd):
    respuesta = subprocess.run(["sudo","useradd","-m","-s","/bin/bash",user],capture_output=True,text=True)

    if respuesta.returncode==0:
        subprocess.run(["sudo","chpasswd"],input="{}:{}\n".format(user,passwd),text=True,check=True)
        print ("Usuario creado con exito")

    else:
        print("Error, usuario no creado")
        print(respuesta.stderr)
# def user_dir_sites_available(user):
#     subprocess.run(["sudo","mkdir","/etc/nginx/sites-available/{}".format(user)],check=True)

def user_web_config_sites_available(user,web,domain):

    web_config = """
server{{
    listen 80;
    server_name {domain} www.{domain};
    
    root /var/www/{user}/{web};
    index index.html;
    
    location / {{
    try_files $uri $uri/ =404;
    }}
    
    access_log /var/log/nginx/{web}.access.log;
    error_log /var/log/nginx/{web}.error.log;

}}
    """.format(web=web,user=user,domain=domain)

    with open("/etc/nginx/sites-available/{}".format(web),"w") as config:

        config.write(web_config)

def user_web_link_sites_enable(web):

    subprocess.run(["ln","-s","/etc/nginx/sites-available/{}".format(web),"/etc/nginx/sites-enabled"],check=True)

    subprocess.run(["systemctl","reload","nginx"],check=True)



def añadir_hosts(dominio):
    ruta = "/etc/hosts"
    entrada = "127.0.1.1   {dominio}.com www.{dominio}.com\n192.168.1.200   {dominio}.com www.{dominio}.com".format(dominio=dominio)

    with open(ruta) as f:
        if entrada in f.read():
            print("La entrada ya existe, no se modifica nada.")
            return

    # tee -a escribe al final del archivo con permisos de root
    subprocess.run(
        ["tee", "-a", ruta],
        input=f"{entrada}\n",
        text=True,
        stdout=subprocess.DEVNULL,  # tee repite la línea por stdout; la ocultamos
        check=True,
    )
    print("Entrada añadida a /etc/hosts.")
