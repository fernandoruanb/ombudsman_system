import mysql.connector
from os import getenv
from dotenv import load_dotenv
from sys import stderr

load_dotenv()

connection = cursor = None

def create() -> None:
	'''That function tries to create a connection with the database and return the cursor and connection'''

	db_host = getenv("DB_HOST") or 'localhost'
	db_port = int(getenv("DB_PORT") or 3306)
	db_user = getenv("DB_USER") or "root"
	db_pass = getenv("DB_PASS") or "password"

	connection = mysql.connector.connect(
		host=db_host,
		port=db_port,
		user=db_user,
		password=db_pass,
		autocommit=False
	)

	if connection.is_connected():
		cursor = connection.cursor()
		print('You are connected =D')
	else:
		print('Failed to connect to the database D=', file=stderr)

	return ((cursor, connection))
