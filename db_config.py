import mysql.connector
def get_db_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="yuktha@2005",
        database="student_db1"
    )
