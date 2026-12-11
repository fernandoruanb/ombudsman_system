from mysql.connector.cursor import MySQLCursorAbstract
from sys import stderr

def get_quantity(cursor: MySQLCursorAbstract, _: None = None) -> int:
	'''That function returns the length, quantity of elements registered, in the complaints\' table'''

	_ = None

	if isinstance(cursor, MySQLCursorAbstract):
		cursor.execute('SELECT COUNT(*) FROM complaints')

		quantity = cursor.fetchone()[0]

		return (quantity)
	else:
		print('Invalid type of data inserted!', file=stderr)
		return -1
