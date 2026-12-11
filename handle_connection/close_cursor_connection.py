from mysql.connector.connection import MySQLConnectionAbstract
from mysql.connector.cursor import MySQLCursorAbstract

def destroy(cursor: MySQLCursorAbstract | None, connection: MySQLConnectionAbstract | None) -> None:
	'''That function closes the connection and cursor of MySQL Connector if they are valid instances of them'''

	if isinstance(cursor, MySQLCursorAbstract):
		cursor.close()
		print('Cursor closed.')
	if isinstance(connection, MySQLConnectionAbstract) and connection.is_connected():
		connection.close()
		print('Connection closed.')
