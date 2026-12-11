import database
import utilities
from sys import stderr
from mysql.connector.connection import MySQLConnectionAbstract
from mysql.connector.cursor import MySQLCursorAbstract

def delete(cursor: MySQLCursorAbstract, connection: MySQLConnectionAbstract, target: str | None = None) -> int:
	'''That function deletes the target complaints the user searched and chose.'''

	if not isinstance(cursor, MySQLCursorAbstract) or not isinstance(connection, MySQLConnectionAbstract) or not isinstance(target, str | None):
		print('Invalid input detected! Please, insert valid ones!', file=stderr)
		return 0

	items = database.get_quantity(cursor)

	if items > 0:

		if not target:
			target = utilities.get_target()

		if target:
			result = database.search(cursor, connection, target)

			if result:
				utilities.show_data(result)

				option = input('\n[Ombudsman] Enter an option >$ ').strip()

				if utilities.ensure_is_number(option):
					option = int(option)

					for line in result:
						if option == line[0]:
							break
					else:
						print('\nInvalid option!', file=stderr)
						return 0

					cursor.execute('DELETE FROM complaints WHERE complaint_id = %s', (option,))

					lines_affected = cursor.rowcount

					if lines_affected == 1:
						cursor.execute('SELECT complaint_id FROM complaints WHERE complaint_id = %s', (option,))
						check = cursor.fetchone()

						if not check:
							connection.commit()
							print('\nTarget erased successfully =D')
						else:
							cursor.rollback()
							print('\nFailed to erase the target D=', file=stderr)
					elif lines_affected > 1:
						cursor.rollback()
						print('\nAn incident happened! We stopped that attempt to delete a complaint.', file=stderr)
					else:
						print('\nNo lines affected D=', file=stderr)

					return lines_affected
				else:
					print('\nPlease enter a valid ID.', file=stderr)
					return 0	
		else:
			print('\nInvalid target, please insert a valid one!', file=stderr)
			return 0
	else:
		print('\nWe do not have any register to be selected to delete D=')
		return 0
