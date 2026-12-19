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

def user_web_config_sites_available(user,web):

    web_config = """
    server{{
        listen 80;
        server_name {web}.com www.{web}.com;
        
        root /var/www/{user}/;
        index index.html;
        
        location / {{
        try_files uri$ uri$/ =404;
        }};
        
        access_log /var/log/nginx/{web}.access.log;
        error_log /var/log/nginx/{web}.error.log;

    }}
    """.format(web=web,user=user)

    with open("/etc/nginx/sites-available/{}".format(web),"w") as config:

        config.write(web_config)

def user_web_link_sites_enable(web):

    subprocess.run(["sudo","ln","-s","/etc/nginx/sites-available/{}".format(web),"/etc/nginx/sites-enable"],check=True)


