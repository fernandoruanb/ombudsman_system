import database
import utilities
from mysql.connector.cursor import MySQLCursorAbstract
from sys import stderr

def show(cursor: MySQLCursorAbstract, _: None = None) -> None:
	'''That function shows all data in complaints\' table'''

	_ = None

	if isinstance(cursor, MySQLCursorAbstract):

		items = database.get_quantity(cursor)

		if items > 0:
			cursor.execute('SELECT * FROM complaints')

			complaints = cursor.fetchall()

			utilities.show_data(complaints)
		else:
			print('\nWe do not have any complaint registered.')
	else:
		print('\nInvalid type of data as argument!', file=stderr)
