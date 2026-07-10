import mysql.connector

connection = mysql.connector.connect(
    host="localhost",
    user="root",
    password="2006Dadogdum",
    database="schooldb"

)
mycursor = connection.cursor()
sql = "INSERT INTO student (name, age, grade) VALUES (%s, %s, %s)"
ogrenciler = [
    ("Ali", 15, "9th"),
    ("Ayşe", 14, "8th"),
    ("Mehmet", 16, "10th"),
    ("Fatma", 15, "9th"),
    ("Ahmet", 17, "11th")
]
mycursor.executemany(sql, ogrenciler)
try:
    connection.commit()
    print(mycursor.rowcount, "kayıt eklendi.")
except mysql.connector.Error as err:
    print(f"Hata oluştu: {err}")
finally:
    mycursor.close()
    connection.close()