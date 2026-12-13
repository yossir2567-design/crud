import mysql.connector
def connect_to_db():
    connection = mysql.connector.connect(
        host="localhost",
        port=3306,
        user="root",
        password="kodkod",
        database="school",
    )
    return connection


def create_table():
    connection = connect_to_db()
    
    try:
        cursor = connection.cursor()
        cursor.execute(
                "CREATE TABLE IF NOT EXISTS students ("
                    "id INT AUTO_INCREMENT PRIMARY KEY,"
                    "name VARCHAR(100) NOT NULL,"
                    "age INT NOT NULL,"
                    "email VARCHAR(100) NOT NULL UNIQUE);")
        connection.commit()
    finally:
        connection.close()
create_table()


def read_table():
    connection = connect_to_db()
    
    try:
        cursor = connection.cursor(dictionary=True)
        cursor.execute("""
                SELECT * FROM students""")
        result = cursor.fetchall()
        return result
    finally:
        connection.close()
        
        
def create__new_student(name, age, email):
    connection = connect_to_db()
    try:
        cursor = connection.cursor()
        cursor.execute("""
                INSERT INTO students (name, age, email)
                VALUES (%s, %s, %s)
                """, (name, age, email))
        connection.commit()
    finally:
        connection.close()
        