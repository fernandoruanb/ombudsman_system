from sys import stderr

def ensure_is_number(item: str) -> bool:
	'''That function ensures a string is made by only digits'''

	if isinstance(item, str):
		if not item:
			return False

		for element in item:
			if ord(element) < 48 or ord(element) > 57:
				return False
		return True

	return False
