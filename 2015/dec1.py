from aocd import get_data, submit

data = get_data(year=2015, day=1)


def solve1(Data):
	return Data.count('(') - Data.count(')')


def solve2(Data):
	floor = 0
	for i, c in enumerate(Data):
		if c == '(':
			floor += 1
		else:
			floor -= 1
		if floor == -1:
			return i + 1


print("Part 1:", solve1(data))
print("Part 2:", solve2(data))