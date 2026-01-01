import mysql.connector
import os
import json

mydb = mysql.connector.connect(
  host="127.0.0.1", # IP Mysql Server.
  user="root",      # User Mysql.
  password="123",   # Password Mysql User.
  database="hola"   # name database.
)

if (mydb.is_connected() == True):
	query = mydb.cursor()
	query.execute("SELECT * FROM persona")
	for tabla in query.fetchall():
		if not os.path.exists("hola.txt"):
			with open("persona.txt", "w") as f:
				f.write(str(tabla) + "\n")
		with open("persona.txt", "w") as f:
			f.write(str(tabla))
else :
	print("No se pudo conectar con la base de datos...")
