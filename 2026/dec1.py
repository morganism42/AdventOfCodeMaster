from aocd import get_data, submit
from collections import defaultdict

data = get_data(day=1, year=2026)


def part1(inp):
	parsed = inp.splitlines()
	dump = defaultdict(int)
	for line in parsed:
		dump[line] += 1
	most = sorted(dump, key=dump.get, reverse=True)[:3]
	least = sorted(dump, key=dump.get, reverse=True)[-3:]
	submit(int(most[0]) * int(most[1]) * int(most[2]), day=1, year=2026, part='a')
	submit(int(least[0]) * int(least[1]) * int(least[2]), day=1, year=2026, part='b')


part1(data)
