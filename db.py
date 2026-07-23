import mysql.connector

db = mysql.connector.connect(
    host="127.0.0.1",
    user="root",
    password="tharun",
    database="smart_attend_ai"
)

cursor = db.cursor()

print("Database Connected Successfully!")
