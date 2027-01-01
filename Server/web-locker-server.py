from flask import Flask, request, jsonify
from flask_cors import cross_origin, CORS
from dotenv import load_dotenv
import mysql.connector,os,resend,json

from werkzeug.exceptions import BadRequestKeyError

from Modules.DB.usuario import add_user,read_user,update_user,delete_user,verify_user
from Modules.DB.codigo_verificacion import generar_codigo_verf,verificar_codigo, caducar_codigo
from Modules.DB.contrasena_temporal import add_passwd_temp,confirmar_registro_passwd

from Modules.DB.web import leer_datos_web_BBDD,modificar_web_BBDD,buscar_web_BBDD

from Modules.NGINX.etc_nginx import añadir_hosts,user_add,user_web_config_sites_available,user_web_link_sites_enable
from Modules.NGINX.var_www import user_dir_www,subir_web,leer_webs,eliminar_web,modificar_web

from Modules.Functions.control_rutas import ruta_relacional
from Server.Modules.Functions.email import enviar_codigo_verificacion

app = Flask("__main__")
CORS(app,origins=["http://{}/".format(os.getenv("HOST"))])

load_dotenv()

print(os.getenv("HOST"))

conn= mysql.connector.connect(user=os.getenv("DB_USER"),database=os.getenv("BBDD"),password=os.getenv("DB_PASSWD"),ssl_disabled=True,host=os.getenv("HOST"))
cursor = conn.cursor()

resend.api_key = os.getenv("TOKEN_EMAIL")

cross_origin()
@app.post("/api/Login")
def login():
    # print(request.form["passwd"])
    user = request.form["user"]
    passwd = request.form["passwd"]

    try:

        if ruta_relacional([user,passwd]):
            raise PermissionError("Datos no validos")

        if read_user(cursor,user,passwd):
            return jsonify(datos="Login con exito",icon="success"), 200
        return jsonify(datos="Usuario o contraseña incorrecta",icon="error"), 401

    except PermissionError:
        return jsonify(data="Datos no validos",icono="error"),400


@app.post("/api/Register")
def register():
    user = request.form["user"]
    passwd= request.form["passwd"]
    email = request.form["email"]

    try:
        if ruta_relacional([user,passwd,email]):
            raise PermissionError("Datos no validos")

        try:
            add_user(cursor,conn,user,passwd,email)
            codigo = generar_codigo_verf(cursor,conn,user)
            cursor.execute("Select email from usuario where usuario=%s",(user,))
            correo = cursor.fetchall()[0][0]
            enviar_codigo_verificacion(user,correo,codigo)

        except mysql.connector.errors.IntegrityError:
            #conn.rollback() #Para deshacer toda la transaccion actual y empezar de nuevo
            return jsonify(datos="Usuario ya existente"), 401
        
        return jsonify(datos="Done"), 201
    
    except PermissionError:
        return jsonify(data="Datos no validos",icono="error"),400


@app.post("/api/regenerar_codigo_de_verificacion")
def regenerar_codigo_de_verificacion():
    user= request.form["user"]

    try:
        if ruta_relacional([user]):
            raise PermissionError("Datos no validos")

        try:
            codigo = generar_codigo_verf(cursor,conn,user)
            if not verify_user(cursor,user):
                raise PermissionError("Usuario no registrado")

            cursor.execute("Select email from usuario where usuario=%s",(user,))
            correo = cursor.fetchall()[0][0]
            enviar_codigo_verificacion(user,correo,codigo)
            return jsonify(datos="Nuevo codigo generado"), 201
        
        except mysql.connector.errors.IntegrityError:
            return jsonify(datos="Regenerando.."),201
        except PermissionError:
            return jsonify(datos="Usuario no registrado"), 401

    except PermissionError:
        return jsonify(data="Datos no validos",icono="error"),400


@app.post("/api/register/verificar_codigo")
def verificar_code_register():
    user = request.form["user"]
    code = request.form["code"]

    try:
        if ruta_relacional([user,code]):
            raise PermissionError("Datos no validos")

        verificacion = verificar_codigo(cursor,conn,user,code)
        
        if verificacion:
            id_CV, passwd = verificacion
            user_add(user,passwd)
            user_dir_www(user)
            caducar_codigo(cursor,conn,user,code)

            return jsonify(datos=True,icon="success"), 200
        
        return jsonify(datos=False,icono="error"), 401

    except PermissionError:
        return jsonify(data="Datos no validos",icono="error"),400
        

@app.post("/api/new-passwd")
def cambiar_contrasena():
    user= request.form["user"]
    code = request.form["passwd"]

    try:
        if ruta_relacional([user,code]):
            raise PermissionError("Datos no validos")

        if verify_user(cursor,user):
            add_passwd_temp(cursor,conn,code,user)

            
            codigo = generar_codigo_verf(cursor,conn,user)
            cursor.execute("Select email from usuario where usuario=%s",(user,))
            correo = cursor.fetchall()[0][0]
            enviar_codigo_verificacion(user,correo,codigo)
            return jsonify(datos=True,icon="success"), 200
        
        return jsonify(datos=False,icon="error"), 404

    except PermissionError:
        return jsonify(data="Datos no validos",icono="error"),400


@app.post("/api/new-passwd/verificar_codigo")
def codigo_verificacion_para_cambiar_contrasena():
    user = request.form["user"]
    code = request.form["code"]

    try:
        if ruta_relacional([user,code]):
            raise PermissionError("Datos no validos")
        
        if verificar_codigo(cursor,conn,user,code):
            passwd=confirmar_registro_passwd(cursor,conn,user)
            update_user(cursor,conn,user,{"contrasena":passwd})
            return jsonify(datos=True,icon="success"), 200
        
        return jsonify(datos=False,icono="error"), 401

    except PermissionError:
        return jsonify(data="Datos no validos",icono="error"),400



@app.post("/api/subir_nueva_web")
def nueva_web():

    user= request.form["user"]

    try:
        if ruta_relacional([user]):
            raise PermissionError("Datos no validos")
        
        web,dominio = subir_web(conn,cursor,request,user)

        if web:
            user_web_config_sites_available(user,web,dominio)
            user_web_link_sites_enable(web)
            añadir_hosts(dominio)

            return jsonify(data=True),200

        return jsonify(data=False), 400
    
    except PermissionError:
        return jsonify(data="Datos no validos o incompletos",icono="error"), 400

    except ValueError:
        return jsonify(data="Datos no validos o incompletos",icono="error"), 400

    except BadRequestKeyError:
        return jsonify(data="Datos no validos o incompletos",icono="error"), 400

    except FileExistsError:
        return jsonify(data="Ya existe esta web",icono="error"), 409

    except mysql.connector.errors.IntegrityError:
        return jsonify(data="Ya existe esta web",icono="error"), 409

        
@app.post("/api/leer_webs")
def leer_web():

    user= request.form["user"]

    try:
        if ruta_relacional([user]):
            raise PermissionError("Datos no validos")
        
        webs=leer_webs(user)

        return jsonify(data=True,webs=webs),200

    except PermissionError:
        return jsonify(data="Datos no validos",icono="error"), 400


@app.post("/api/leer_datos_web")
def leer_datos_webs():

    user = request.form["user"]
    web = request.form["web"]

    datos_web = leer_datos_web_BBDD(conn,cursor,user,web)

    if datos_web:

        fecha = datos_web[5].strftime("%d/%m/%Y")
        print(fecha)

        return jsonify(data={"nombre":datos_web[0],"dominio":datos_web[1],"alias":datos_web[2],"email":datos_web[3],"descripcion":datos_web[4],"fecha_registro": fecha}), 200 

    return jsonify(data=datos_web),200

@app.post("/api/buscar_web")
def buscar_webs():

    user = request.form["user"]
    web = request.form["web"]

    busqueda = buscar_web_BBDD(conn,cursor,user,web)
    print(busqueda)

    return jsonify(data=busqueda), 200

@app.post("/api/modificar_web")
def modificar_webs():

    user= request.form["user"]
    web = request.form["web"]
    datos = json.loads(request.form["datos"])

    print(datos)

    try:

        if ruta_relacional([user]):
            raise PermissionError("Datos no validos")

        valor = list(datos.values())

        if all(x == "" for x in valor):

            raise ValueError("Datos inavlidos o incompletos")

        elif (datos["nombre"] and not datos["dominio"]) or (not datos["nombre"] and datos["dominio"]):

                raise KeyError("Debe rellenar el nombre si rellena el dominio y viceversa") 


        elif datos["nombre"] and datos["dominio"]:
            #Elimina los enlaces, sites-available y cambia el nombre de la web en /var/www
            modificar_web(user,web,datos)

            #Crea un nuevo sites-available
            user_web_config_sites_available(user,datos["nombre"],datos["dominio"])

            #Crea un nuevo enlace del available en enable
            user_web_link_sites_enable(datos["nombre"])


        modificar_web_BBDD(conn,cursor,user,web,datos)
        return jsonify(data="Modificacion con exito",icono="success"), 200

    except PermissionError:
        return jsonify(data="Datos no invalidos",icono="error"), 400

    except FileExistsError:
        return jsonify(data="Ya existe esta web",icono="error"), 409

    except ValueError:
        return jsonify(data="Datos invalidos o incompletos",icono="error"), 400

    except KeyError:
        return jsonify(data="Debe rellenar el nombre si rellena el dominio y viceversa",icono="error"), 405


@app.post("/api/eliminar_web")
def eliminar_webs():

    user= request.form["user"]
    web = request.form["web"]

    try:
        if ruta_relacional([user]):
            raise PermissionError("Datos no validos")
        
        if not eliminar_web(conn,cursor,user,web):

            return jsonify(data=False,respuesta="Web no elimindada con exito")
        
        return jsonify(data=True,respuesta="Web elimindada con exito",webs=web)

    except PermissionError:
        return jsonify(data="Datos no validos",icono="error"), 400



if __name__ =="__main__":
    app.run(host="0.0.0.0",port=8080,debug=True)