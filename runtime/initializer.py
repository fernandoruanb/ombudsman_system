from mysql.connector.cursor import MySQLCursorAbstract
from mysql.connector.connection import MySQLConnectionAbstract
from sys import stderr

def initialization(cursor: MySQLCursorAbstract, connection: MySQLConnectionAbstract):
	if isinstance(cursor, MySQLCursorAbstract) and isinstance(connection, MySQLConnectionAbstract):
		# these queries do not need the connection.commit() in the final because they already do it automatically

		cursor.execute('''
			CREATE DATABASE IF NOT EXISTS ombudsman
		''')

		cursor.execute('USE ombudsman')

		cursor.execute('''CREATE TABLE IF NOT EXISTS complaints(
			complaint_id INT AUTO_INCREMENT PRIMARY KEY,
			subject VARCHAR(100) NOT NULL,
			created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
		)
		''')

	else:
		print('\nInvalid type of data in the input.', file=stderr)
