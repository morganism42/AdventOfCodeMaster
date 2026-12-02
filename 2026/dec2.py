from collections import defaultdict

from aocd import get_data, submit


def part1():
	program = get_data(day=2, year=2026)
	waypoints = {'r': 0, 'o': 1, 'y': 2, 'g': 3, 'b': 4, 'v': 5}
	test = 'vbgyor'
	loc = 0
	travel = 0
	for inst in list(program):
		if waypoints[inst] > loc:
			travel += waypoints[inst] - loc
		elif waypoints[inst] < loc:
			travel += 6 - (loc - waypoints[inst])
		else:
			travel += 6
		loc = waypoints[inst]
	submit(travel, day=2, part='a')


def part2():
	program = get_data(day=2, year=2026)
	insts = defaultdict(int)
	for i in list(program):
		insts[i] += 1
	order = 'rvbgyo'
	travel = 1
	for color in order:
		# only works if all colors are present
		travel += insts[color] * 6 - 1
	submit(travel, day=2, part='b')


part2()
