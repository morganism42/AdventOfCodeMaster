from aocd import get_data, submit
from sympy import false

Data = get_data(year=2026, day=4)


def instlength(code):
	code = list(code)
	# checks the case where nothing matters
	if set(code) == {'?'}:
		return 1
	else:
		# generates blank instruction cards
		for i in range(1, len(code)):
			insts = ['?'] * i
			bad = False
			# iterates the start position for checking the instructions
			for n in range(0, len(code), i):
				for x, elem in enumerate(insts):
					# writes and checks the instructions
					if x + n >= len(code):
						return i
					elif elem == '?':
						insts[x] = code[n + x]
					elif elem != code[n + x] and code[n + x] != '?':
						bad = True
						break
				if bad:
					break
			else:
				return i
	return len(code)


def part1(data):
	data = data.splitlines()
	count = 0
	for code in data:
		count += instlength(code)
	print(count)


def part2(data):
	data = data.replace('\n', '')
	print(instlength(data))
