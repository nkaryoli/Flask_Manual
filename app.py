from flask import Flask, jsonify, redirect, render_template, request, url_for
import pymysql

app = Flask(__name__)

def get_connection():
    connection = pymysql.connect(
    host="127.0.0.1",
    user="root",
    password="Carmen.Jonkar1",
    database="testddbb",
    cursorclass=pymysql.cursors.DictCursor
    )
    return connection

@app.route("/")
def hello_world():
    return render_template("home.html")


@app.route("/db")
def db_status():
    try:
        connection = get_connection()
        connection.close()
        return jsonify({
            "ok": True,
            "mensaje": "Conexión correcta con la base de datos"
        })
    except Exception as error:
        return jsonify({
            "ok": False,
            "error": str(error)
        }), 500

@app.route("/users")
def list_users():
    try:
        connection = get_connection()
        cursor = connection.cursor()

        cursor.execute("SELECT * FROM users ORDER BY id")
        users = cursor.fetchall()

        cursor.close()
        connection.close()

        return jsonify(users)
    except Exception as error:
        return jsonify({
            "ok": False,
            "error": str(error)
        }), 500
    
@app.route("/users/<int:user_id>")
def get_user(user_id):
    try:
        connection = get_connection()
        cursor = connection.cursor()

        cursor.execute(
            "SELECT * FROM users WHERE id = %s",
            (user_id,)
        )

        user = cursor.fetchone()
        cursor.close()
        connection.close()

        if user is None:
            return jsonify({
            "error": "User not found"
        }), 404

        return jsonify(user)
    except Exception as error:
        return jsonify({
            "ok": False,
            "error": str(error)
        }), 500
    

@app.route("/users", methods=["POST"])
def create_user():
    name = request.form.get("name")
    email = request.form.get("email")
    if not name or not email:
        return jsonify({
        "error": "Namer or email are missing"
        }), 400
    try:
        connection = get_connection()
        cursor = connection.cursor()
        cursor.execute(
            "INSERT INTO users (name, email) VALUES (%s, %s)",
            (name, email)
        )
        connection.commit()
        new_id = cursor.lastrowid
        cursor.close()
        connection.close()
        return redirect(url_for("get_user", user_id=new_id))
    except Exception as error:
        return jsonify({
            "ok": False,
            "error": str(error)
        }), 50