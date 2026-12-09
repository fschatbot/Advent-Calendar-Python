#!/usr/bin/env python
# -*- coding: utf-8 -*-

split_data = True
completed = 1
raw_data = None # Not To be touched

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

step_opposite = { # The opposite of steping in one direction!
	'>': '<',
	'^': 'v',
	'<': '>',
	'v': '^'
}

step_map = { # direction symbol to dx, dy
	'v': (0, 1),
	'>': (1, 0),
	'^': (0, -1),
	'<': (-1, 0)
}

	
def fix_grid(grid):
	w, h = len(grid[0]), len(grid)
	assert all(len(line) == w for line in grid) # Forcing the grid to be rectangle!
	grid = [row[:] for row in grid] # Deep-copy!

	# Optimized by queuing the "." we look at rather than looping the whole grid
	queue = [x for x in range(w * h) if grid[int(x // w)][x % w] == '.']
	while queue:
		item = queue.pop(0)
		x, y = item % w, int(item // w)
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
		grid[y][x] = trace_mapping[valid]
		# Update all four surrounding traces!
		for dir in global_valid:
			dx, dy = step_map[dir]
			nx, ny = x + dx, y + dy
			if grid[ny][nx] != '.': continue
			queue.append(ny * w + nx)


	return grid

def calculate_cost(grid):
	w, h = len(grid[0]), len(grid)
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
			cost += base_cost.get(grid[y][x], 0) * mult

	return cost

def part1(data):
	grid = [[x for x in line] for line in data]
	grid = fix_grid(grid)
	open('2026/inputs/9.dump.txt', 'w').write('\n'.join(''.join(line) for line in grid))
	cost = calculate_cost(grid)	

	return cost

def is_valid(grid):
	# Given a complete circuit, checks if the entire circuit is one big loop
	w, h = len(grid[0]), len(grid)
	visited = 0
	last_travel = '^'
	x, y = 0, 0
	while True:
		if visited != 0 and x == 0 and y == 0: break # We have reached the start
		visited += 1
		if grid[y][x] in '#.': return False
		new_dir = [d for d in incoming[grid[y][x]] if d != last_travel]
		assert len(new_dir) == 1, new_dir
		new_direction = step_opposite[new_dir[0]]
		dx, dy = step_map[new_direction]
		x, y = x + dx, y + dy
		last_travel = new_direction


	visited += sum(1 for x in range(w) for y in range(h) if grid[y][x] == '#')
	return visited == w * h


def part2(data):
	# TODO: Optimizations required. Running a BFS algorithm wont work cause the depth is ~600.
	grid = fix_grid([[x for x in line] for line in data])
	w, h = len(grid[0]), len(grid)

	queue = [grid]
	while queue:
		item = queue.pop()
		
		cx, cy = -1, -1
		traces = '|-F7LJ'
		for y in range(h):
			for x in range(w):
				if item[y][x] != '.': continue
				force_travel = []
				valid_travel = []
				for dir in '^v<>':
					dx, dy = step_map[dir]
					nx, ny = x + dx, y + dy
					if not (0 <= nx < w) or not (0 <= ny < h): continue
					if dir not in incoming[item[ny][nx]]: continue
					if item[ny][nx] != '.':
						force_travel.append(dir)
					else:
						valid_travel.append(dir)
				assert len(force_travel) < 2, "What?"
				if len(force_travel) == 0 and len(valid_travel) == 0: # This one has an unfixable trace
					cx, cy = -1, -1
					break
				if len(force_travel) == 0: continue
				possible_trace = []
				for dirs, tr in trace_mapping.items():
					if (dirs[0] in valid_travel and dirs[1] in force_travel) or (dirs[1] in valid_travel and dirs[0] in force_travel):
						possible_trace.append(tr)

				if len(possible_trace) < len(traces):
					cx, cy = x, y
					traces = possible_trace
				if len(traces) == 2:
					break # We have achieved the minimum
			else:
				continue
			break
		if cx == -1 and cy == -1:
			if is_valid(item):
				return calculate_cost(item)
			else:
				continue
		# We now have cx and cy as element we will change!
		for trace in traces:
			item[cy][cx] = trace
			try:
				queue.append(fix_grid(item))
			except AssertionError:
				# If the current grid forces T joints to exist. Then it is an invalid trace
				pass

	print("The motherboard cannot be resolved!")