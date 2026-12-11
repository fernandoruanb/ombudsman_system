import mysql.connector
import handle_connection
import runtime
from sys import stderr

'''
        Aluno: Fernando Ruan Barbosa Silva
        Instituição: Unifacisa
        Professor: Daniel Abella
        Curso: Sistemas de Informação
        Turno: noturno

        Projeto Fase 2, Programação em Linguagem Estruturada
'''

cursor = connection = None

try:
	# Get the connection
	cursor, connection = handle_connection.create()

	if cursor and connection:
		runtime.initialization(cursor, connection)
		runtime.run(cursor, connection)

	# Destroy the connection
	handle_connection.destroy(cursor, connection)

	# Make sure to put everything as None to avoid another attempt to close cursor and connection
	cursor = connection = None

except mysql.connector.Error as err:
	if err.errno == 2003:
		print('Your SGBD is off D=', file=stderr)
	else:
		print(err, file=stderr)
except ValueError:
	print('Please, insert valid values and not give a letter where we expect a number, for example.', file=stderr)
except Exception as err:
	print(err, file=stderr)
finally:
	handle_connection.destroy(cursor, connection)
