import mysql.connector

def get_connection():
    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password="Irene", 
        database="student_performance"
    )
    return conn
