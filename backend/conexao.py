import mysql.connector

def conectar():
    return mysql.connector.connect(
        host = 'localhost',
        user = 'root',
        password = 'admin21',
        database = 'protutorial'
    )