import random
from flask import Blueprint, Flask, render_template, render_template_string, request, redirect, session, url_for
from pymongo import MongoClient
from datetime import datetime
from ..database import usersCollection

auth_bp = Blueprint('auth', __name__, template_folder='../templates/')


@auth_bp.route('/login', methods=["GET", "POST"])
def login():
    if "user" in session:
        return redirect(url_for('chat.index'))

    if request.method == "POST":
        #cojemos los valores del form 
        email = request.form["email"]
        contrasena = request.form["password"]
        # buscamos al usuario
        usuario_encontrado = usersCollection.find_one(
            {"email": email,
             "password": contrasena }
        )
 
        # si el usuario existe y las contraseñas coinciden se crean las variables de sesion y se pasa a la pagina de mesas
        if usuario_encontrado:
            session["user"] = usuario_encontrado["username"]
            session["email"] = email
            session["is_admin"] = usuario_encontrado["role"]
            #user_id = session["user"]

            return redirect(url_for("chat.index"))
        # si te equivocas se vuelve a abrir el login pero con un error
        return render_template("login.html", error="Credenciales incorrectas")
    
    return render_template("login.html")

@auth_bp.route('/register', methods=["GET", "POST"])
def register():
    return