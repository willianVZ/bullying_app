import mysql.connector

def get_connection():
    return mysql.connector.connect(
        host="localhost",   # servidor do MySQL no XAMPP
        user="root",        # usuário do MySQL (padrão do XAMPP)
        password="",        # senha (em branco por padrão no XAMPP)
        database="bullying_app"  # nome do banco que você criou no phpMyAdmin
    )
