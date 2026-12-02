from aocd import get_data, submit
from functools import cache
from tqdm import tqdm

from sympy import false

data = get_data(day=21, year=2024)
test = '''029A'''
'''980A
179A
456A
379A'''
numpad = {'7': (0, 0), '8': (0, 1), '9': (0, 2), '6': (1, 2), '5': (1, 1), '4': (1, 0), '3': (2, 2), '2': (2, 1), '1': (2, 0), '0': (3, 1), 'A': (3, 2)}
arrows = {'^': (0, 1), 'A': (0, 2), '<': (1, 0), 'v': (1, 1), '>': (1, 2)}


def parse(Data):
	return (tuple(['A'] + list(row)) for row in Data.splitlines())


@cache
def pathing1(start, end, keys):
	dprob = False
	lprob = False
	uprob = False
	if keys:
		spos = numpad[start]
		epos = numpad[end]
		if epos[0] == 3 and spos[1] == 0:
			dprob = True
		if epos[1] == 0 and spos[0] == 3:
			lprob = True
	else:
		spos = arrows[start]
		epos = arrows[end]
		if epos[0] == 0 and spos[1] == 0:
			uprob = True
		if epos[1] == 0 and spos[0] == 1:
			lprob = True
	path = []
	if spos[1] > epos[1] and not lprob:
		for i in range(epos[1], spos[1]):
			path.append('<')
	if spos[0] < epos[0] and not dprob:
		for i in range(spos[0], epos[0]):
			path.append('v')
	if spos[0] > epos[0] and not uprob:
		for i in range(epos[0], spos[0]):
			path.append('^')
	if spos[1] < epos[1]:
		for i in range(spos[1], epos[1]):
			path.append('>')
	if spos[1] > epos[1] and lprob:
		for i in range(epos[1], spos[1]):
			path.append('<')
	if spos[0] < epos[0] and dprob:
		for i in range(spos[0], epos[0]):
			path.append('v')
	if spos[0] > epos[0] and uprob:
		for i in range(epos[0], spos[0]):
			path.append('^')
	return path + ['A']


def part1(Data):
	Data = parse(Data)
	ans = 0
	for code in Data:
		paths = [['A', ]]
		for button in range(1, len(code)):
			paths[-1] += (pathing1(code[button - 1], code[button], True))
		paths.append(['A'])
		for button in range(1, len(paths[-2])):
			paths[-1] += (pathing1(paths[-2][button - 1], paths[-2][button], False))
		paths.append([])
		for button in range(1, len(paths[-2])):
			paths[-1] += (pathing1(paths[-2][button - 1], paths[-2][button], False))
		ans += len(paths[-1]) * int(''.join(code[1:-1]))
	print(ans)


def part2(Data):
	@cache
	def arrowfinder(start, end, keys):
		dprob = False
		lprob = False
		uprob = False
		if keys:
			spos = numpad[start]
			epos = numpad[end]
			if epos[0] == 3 and spos[1] == 0:
				dprob = True
			if epos[1] == 0 and spos[0] == 3:
				lprob = True
		else:
			spos = arrows[start]
			epos = arrows[end]
			if epos[0] == 0 and spos[1] == 0:
				uprob = True
			if epos[1] == 0 and spos[0] == 0:
				lprob = True
		path = []
		if spos[1] > epos[1] and not lprob:
			for i in range(epos[1], spos[1]):
				path.append('<')
		if spos[0] < epos[0] and not dprob:
			for i in range(spos[0], epos[0]):
				path.append('v')
		if spos[0] > epos[0] and not uprob:
			for i in range(epos[0], spos[0]):
				path.append('^')
		if spos[1] < epos[1]:
			for i in range(spos[1], epos[1]):
				path.append('>')
		if spos[1] > epos[1] and lprob:
			for i in range(epos[1], spos[1]):
				path.append('<')
		if spos[0] < epos[0] and dprob:
			for i in range(spos[0], epos[0]):
				path.append('v')
		if spos[0] > epos[0] and uprob:
			for i in range(epos[0], spos[0]):
				path.append('^')
		path += ['A']
		return path

	@cache
	def pathing2(start, end, keys, loops):
		path = arrowfinder(start, end, keys)
		loops -= 1
		if loops == 0:
			return path
		path = ['A'] + path
		for i in range(loops):
			newpath = []
			for n in range(1, len(path)):
				newpath += arrowfinder(path[n - 1], path[n], keys)[1:]
			path = newpath
		return path[1:]

	Data = parse(Data)
	ans = 0
	for code in Data:
		paths = [['A', ]]
		for button in range(1, len(code)):
			paths[-1] += (pathing2(code[button - 1], code[button], True, 1))
		paths.append(['A'])
		for button in range(1, len(paths[-2])):
			paths[-1] += (pathing2(paths[-2][button - 1], paths[-2][button], False, 25))
		print(''.join(code[1:]), ''.join(paths[-1]))
		ans += (len(paths[-1]) - 1) * int(''.join(code[1:-1]))
	print(ans)


part2(test)
