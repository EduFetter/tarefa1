from flask import Flask, render_template, redirect, request, session
from gpiozero import LED
from random import choice
import sqlite3

led = LED(17)  # GPIO pin for the LED

vis = 0
curiosidades = [
    "Gosto muito de programar em Python.",
    "Adoro jogar Andebol e jogo no SCP",
    "Tenho vários cubos mágicos",
    "Tenho 4 irmãos, 2 rapazes e 2 raparigas",
    "A minha cadela chama-se Zucca(abóbora em italiano, pois era laranja quando a adotámos) e é mais velha que eu, tem 17 anos",
]

app = Flask(__name__)
app.secret_key = "Gidsel"

@app.route('/')
def index():
    curiosidade = choice(curiosidades)
    global vis
    vis += 1

    return render_template("index.html",
                           user=session.get('login'),
                           led_status=led.is_lit,
                           visitas=vis,
                           curiosidade=curiosidade)


@app.route('/led/<string:status>')
def led_page(status):
    global led
    if status == "ON":
        led.on()
        return redirect('/')
    elif status == "OFF":
        led.off()
        return redirect('/')
    else:
        return "ERROR", 404

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        login = request.form["name"]
        password = request.form["password"]

        connection = sqlite3.connect("db.sqlite3")
        cursor = connection.cursor()

        command = "SELECT * FROM Users WHERE login = ? AND password = ?"
        data = (login, password)

        cursor.execute(command, data)
        user = cursor.fetchone()

        connection.close()

        if user:
            session['login'] = login
            return redirect('/')
        return "Invalid login"

    return render_template("login.html")

app.run(host="0.0.0.0", port=8082,  debug=True, use_reloader=False) 