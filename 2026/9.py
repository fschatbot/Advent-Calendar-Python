#!/usr/bin/env python
# -*- coding: utf-8 -*-

split_data = True
completed = 1
raw_data = None # Not To be touched

def part1(data):
	incoming = { # Given a particular trace. What incoming directions can it handle
		'#': '',
		'|': 'v^',
		'-': '<>',
		'F': '^<',
		'7': '^>',
		'L': 'v<',
		'J': 'v>',
		'.': '<>v^'
	}

	trace_mapping = { # Given a particular direction flow, which trace represents it!
		'v>': 'F',
		'v<': '7',
		'^>': 'L',
		'^<': 'J',
		'^v': '|',
		'<>': '-'
	}

	step_map = { # direction symbol to dx, dy
		'v': (0, 1),
		'>': (1, 0),
		'^': (0, -1),
		'<': (-1, 0)
	}

	grid = [[x for x in line] for line in data]
	w, h = len(grid[0]), len(grid)
	assert all(len(line) == w for line in grid) # Forcing the grid to be rectangle!

	updated = True
	while updated:
		updated = False
		for y in range(h):
			for x in range(w):
				if grid[y][x] != '.': continue
				# What directions can we travel?
				trace_valid = []
				global_valid = []
				for dir in '^v<>':
					dx, dy = step_map[dir]
					nx, ny = x + dx, y + dy
					if not (0 <= nx < w) or not (0 <= ny < h): continue
					if dir not in incoming[grid[ny][nx]]: continue
					global_valid.append(dir)
					if grid[ny][nx] != '.':
						trace_valid.append(dir)

				assert len(trace_valid) <= 2, "Trace valid exceed and demands a T or + trace!"
				valid = ''.join(trace_valid if len(trace_valid) == 2 else global_valid)
				if len(valid) != 2: continue
				updated = True
				grid[y][x] = trace_mapping[valid]

	# for line in grid:
	# 	print(''.join(line))

	# Now we calculate the total cost of the grid
	base_cost = {
		'|': 2,
		'-': 3,
		'F': 5,
		'7': 7,
		'L': 11,
		'J': 13
	}
	cost = 0
	for y in range(h):
		for x in range(w):
			mult = 1 + y + 1000 * x
			# print(mult, y, x, base_cost.get(grid[y][x], 0), grid[y][x])
			cost += base_cost.get(grid[y][x], 0) * mult

	return cost


def part2(data):
	...