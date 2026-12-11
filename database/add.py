from sys import stderr
from mysql.connector.cursor import MySQLCursorAbstract
from mysql.connector.connection import MySQLConnectionAbstract

def add(cursor: MySQLCursorAbstract, connection: MySQLConnectionAbstract) -> int:
	''' That function adds a new complaint in the complaints\' table'''

	if isinstance(cursor, MySQLCursorAbstract) and isinstance(connection, MySQLConnectionAbstract):
		complaint = input('\n[Ombudsman] Enter the complaint >$ ').strip()

		if complaint:
			cursor.execute('INSERT INTO complaints(subject) VALUES (%s)', (complaint,))

			lines_affected, rowid = cursor.rowcount, cursor.lastrowid

			if lines_affected == 1:
				cursor.execute('SELECT complaint_id, subject FROM complaints WHERE complaint_id = %s AND subject = %s', (rowid, complaint))

				check = cursor.fetchone()

				if check and check[0] == rowid and check[1] == complaint:
					connection.commit()
					print(f'\nComplaint registered with success in ID {rowid} =D')
				else:
					cursor.rollback()
					print('\nFailed to add exactly what you want D=', file=stderr)
			elif lines_affected > 1:
				cursor.rollback()
				print('\nAn incident happened, we stopped that attempt to add a new complaint D=', file=stderr)
			else:
				print('\nNo lines affected D=', file=stderr)

			return lines_affected

		else:
			print('\nPlease, insert a valid complaint, not an empty one!', file=stderr)
			return 0
	else:
		print('\nInvalid type of data inserted!', file=stderr)
		return 0
