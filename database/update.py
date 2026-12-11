import database
import utilities
from sys import stderr
from mysql.connector.cursor import MySQLCursorAbstract
from mysql.connector.connection import MySQLConnectionAbstract

def update(cursor: MySQLCursorAbstract, connection: MySQLConnectionAbstract, target: str | None = None):
	'''That function allows users to update any complain by typing the complain\'s id code got in the search'''

	if isinstance(cursor, MySQLCursorAbstract) and isinstance(connection, MySQLConnectionAbstract) and isinstance(target, str | None):
		item = database.get_quantity(cursor)

		if item > 0:

			if not target:
				target = utilities.get_target()

			if target:
				result = database.search(cursor, connection, target)
				utilities.show_data(result)

				option = input('\n[Ombudsman] Enter an option >$ ').strip()

				if utilities.ensure_is_number(option):
					option = int(option)
					for check in result:
						if option == check[0]:
							break
					else:
						print('\nInvalid option detected! Please, insert a valid one!', file=stderr)
						return 0

					new_complain = ''

					while not new_complain:
						new_complain = input('\nInsert the new complain to update: ').strip()

					cursor.execute('UPDATE complaints SET subject = %s WHERE complaint_id = %s', (new_complain, option))
					lines_affected = cursor.rowcount

					if lines_affected == 1:
						cursor.execute('SELECT subject FROM complaints WHERE complaint_id = %s', (option,))
						check = cursor.fetchone()

						if not check or check[0] != new_complain:
							cursor.rollback()
							print('\nFailed to update the complaint D=', file=stderr)
						else:
							connection.commit()
							print('\nComplain updated with success =D')
					elif lines_affected > 1:
						cursor.rollback()
						print('An incident happened! We stopped that attempt to update a complaint.', file=stderr)
					else:
						print('\nNo lines affected D=', file=stderr)

					return lines_affected
				else:
					print('\nOnly digits, please!', file=stderr)
					return 0
			else:
				print('\nPlease, we need a valid target!', file=stderr)
				return 0
		else:
			print('\nWe do not have any register to update D=', file=stderr)
			return 0
	else:
		print('\nInvalid type of data in the input!', file=stderr)
		return 0
