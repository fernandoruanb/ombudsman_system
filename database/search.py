import database
import utilities
from sys import stderr
from mysql.connector.cursor import MySQLCursorAbstract

def search(cursor: MySQLCursorAbstract, _: None = None, target: str | None = None) -> list | None:
	'''That function allows users to search complaints in the complaints\' table'''

	_ = None

	if isinstance(cursor, MySQLCursorAbstract) and isinstance(target, str | None):
		items = database.get_quantity(cursor)

		if items > 0:

			if not target:
				target = utilities.get_target()

			if target:
				cursor.execute('SELECT * FROM complaints WHERE subject LIKE %s', (f'%{target}%',))

				result = cursor.fetchall()

				if result:
					return result

				print('\nThe target is not in any register D=')
				return None
			else:
				print('\nPlease, insert a valid value to check', file=stderr)
				return None

		print('\nWe do not have any register to search D=')
		return None
	else:
		print('\nInvalid type of data in the input!', file=stderr)
		return None
