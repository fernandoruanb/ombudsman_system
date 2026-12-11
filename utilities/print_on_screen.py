def show_data(data: list | tuple | set | int) -> None:
	'''That function handles with the output to the user being the main pattern for every function I have.'''

	if isinstance(data, list | tuple | set):
		# Choosing just 3 fields, I believe it is good because I can control what I want to show to the user

		if data:
			for item in data:
				if len(item) >= 3:
					print(f'\nID: {item[0]}\nComplain: {item[1]}\nCreated at: {item[2]}')
		else:
			print('\nWe do not have anything to search/delete/show/update.')

	elif isinstance(data, int):
		# That is my pattern for integer output like for quantity of lines affected or found in a search 
		print(f'\n{data} registers found/processed.')
