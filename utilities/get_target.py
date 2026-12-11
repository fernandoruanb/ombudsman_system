def get_target() -> str | None:
	'''That function makes automatic the process of getting a target'''

	target = input('\n[Ombudsman] Enter the target >$ ').strip()
	if target:
		return target
	return None
