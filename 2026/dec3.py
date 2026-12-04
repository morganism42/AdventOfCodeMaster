from itertools import count

from aocd import get_data, submit

Data = get_data(year=2026, day=3)
test = '''#.###
.##.#
##.##
.#.#.
.##.#'''


def part1(data):
	data = [list(line) for line in data.splitlines()]
	count = 0
	for x, row in enumerate(data[:-1]):
		for y, spot in enumerate(row[:-1]):
			if spot == '#':
				for z, place in enumerate(row[y + 1:], 1):
					if x + z >= len(row):
						break
					if place == '#':
						if data[x + z][y] == '#' == data[x + z][y + z]:
							count += 1
	submit(count, day=3, part='a')


def part2(data):
	data = [list(line) for line in data.splitlines()]
	count = 0
	for x in range(len(data) - 1):
		for y in range(len(data) - 1):
			if data[x][y] == '#':
				found = {}
				for x2 in range(x, len(data)):
					for y2 in range(y + 1, len(data)):
						if data[x2][y2] == '#':
							xdf = x2 - x
							ydf = y2 - y
							if y - xdf < 0 or x2 + ydf >= len(data):
								pass
							elif data[x + ydf][y - xdf] == '#' and data[x2 + ydf][y2 - xdf] == '#':

								count += 1
	submit(count, year=2026, day=3, part='b')


part2(Data)
