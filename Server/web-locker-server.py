from flask import Flask, request, jsonify
from flask_cors import cross_origin, CORS
from dotenv import load_dotenv
import mysql.connector,os,resend

from Modules.BBDD.usuario import add_user,read_user,update_user,delete_user,verify_user
from Modules.BBDD.codigo_verificacion import generar_codigo_verf,verificar_codigo, caducar_codigo
from Modules.BBDD.contrasena_temporal import add_passwd_temp,confirmar_registro_passwd


app = Flask("__main__")
CORS(app,origins=["http://192.168.1.129/"])

load_dotenv()

conn= mysql.connector.connect(user=os.getenv("USER"),database=os.getenv("BBDD"),password=os.getenv("PASSWD"),ssl_disabled=True)
cursor = conn.cursor()

resend.api_key = os.getenv("TOKEN_EMAIL")

cross_origin()
@app.post("/api/Login")
def login():
    # print(request.form["passwd"])
    user = request.form["user"]
    passwd = request.form["passwd"]
    if read_user(cursor,user,passwd):
        return jsonify(datos="Login con exito",icon="success"), 200
    return jsonify(datos="Usuario o contraseña incorrecta",icon="error"), 401

@app.post("/api/Register")
def register():
    user = request.form["user"]
    passwd= request.form["passwd"]
    email = request.form["email"]

    try:
        add_user(cursor,conn,user,passwd,email)
    except mysql.connector.errors.IntegrityError:
        #conn.rollback() #Para deshacer toda la transaccion actual y empezar de nuevo
        return jsonify(datos="Usuario ya existente"), 401
    
    generar_codigo_verf(cursor,conn,user)
    return jsonify(datos="Done"), 201

@app.post("/api/regenerar_codigo_de_verificacion")
def regenerar_codigo_de_verificacion():
    user= request.form["user"]
    try:
        generar_codigo_verf(cursor,conn,user)
        return jsonify(datos="Nuevo codigo generado"), 201
    except mysql.connector.errors.IntegrityError:
        return jsonify(datos="Regenerando.."),201

@app.post("/api/register/verificar_codigo")
def verificar_code_register():
    user = request.form["user"]
    code = request.form["code"]
    
    if verificar_codigo(cursor,conn,user,code):
        caducar_codigo(cursor,conn,user,code)
        return jsonify(datos=True,icon="success"), 200
    
    return jsonify(datos=False,icono="error"), 401

@app.post("/api/new-passwd")
def contrasena_temporal():
    user= request.form["user"]
    code = request.form["passwd"]

    if verify_user(cursor,user):
        add_passwd_temp(cursor,conn,code,user)
        generar_codigo_verf(cursor,conn,user)
        return jsonify(datos=True,icon="success"), 200
    
    return jsonify(datos=False,icon="error"), 404

@app.post("/api/new-passwd/verificar_codigo")
def verificar_code_passwd():
    user = request.form["user"]
    code = request.form["code"]
    
    if verificar_codigo(cursor,conn,user,code):
        passwd=confirmar_registro_passwd(cursor,conn,user)
        update_user(cursor,conn,user,{"contrasena":passwd})
        return jsonify(datos=True,icon="success"), 200
    
    return jsonify(datos=False,icono="error"), 401


if __name__ =="__main__":
    app.run(host="0.0.0.0",port=8080,debug=True)