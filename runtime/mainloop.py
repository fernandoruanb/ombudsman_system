import database
import mysql.connector
import utilities
from sys import stderr
from mysql.connector.cursor import MySQLCursorAbstract
from mysql.connector.connection import MySQLConnectionAbstract

def run(cursor: MySQLCursorAbstract, connection: MySQLConnectionAbstract) -> None:
	'''That function runs the ombudsman system and it is the heart of everything in my program'''

	if isinstance(cursor, MySQLCursorAbstract) and isinstance(connection, MySQLConnectionAbstract):
		try:
			functionalities = (
				'\n1) Show complaints', 
				'2) Add complaint',
				'3) Search complaints',
				'4) Remove complaints',
				'5) Quantity of complaints',
				'6) Update complaints',
				'7) Exit\n'
			)
		
			while True:
		
				print('\nOmbudsman System')
		
				for functionality in functionalities:
					print(functionality)
		
				functionalities_map = {
					'1': database.show,
					'2': database.add,
					'3': database.search,
					'4': database.delete,
					'5': database.get_quantity,
					'6': database.update,
					'7': database.shutdown
				}

				option = input('[Ombudsman] Choose an option >$ ').strip()

				if option:
					function = functionalities_map.get(option, None)
	
					if function is not None:
						data = function(cursor, connection)
						if data is not None:
							utilities.show_data(data)
					else:
						print('\nInvalid option! Please insert a valid one.', file=stderr)
				else:
					print('\nPlease, insert a non-empty option.', file=stderr)
	
		except SystemExit:
			print('\nThank you to use our program =D', end='\n\n')
		except mysql.connector.Error as err:
			if err.errno == 2013:
				print('\nYou lost the connection to SGBD.', end='\n\n', file=stderr)
			elif err.errno == 1146:
				print('\nYour table is off D=.', end='\n\n', file=stderr)
			else:
				print(err, end='\n\n', file=stderr)
		except (KeyboardInterrupt, EOFError):
			print('\nThank you to use our Ombudsman System =D', end='\n\n')
		except Exception as err:
			print(err, end='\n\n', file=stderr)
	else:
		print('\nInvalid cursor and connection detected!', file=stderr)
