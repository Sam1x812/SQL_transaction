import mysql.connector

db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="1234",
    database="bank_app"
)

cursor = db.cursor()

print("DATABASE CONNECTED")