#!/usr/bin/env python
# -*- coding: utf-8 -*-

import numpy as np

def parseAdjacency(data):
	hashmap = {}
	for line in data.split('\n'):
		initial, connections = line.split('-')
		connections = connections.split(',')
		hashmap[initial] = hashmap.get(initial, set())
		hashmap[initial].update(connections)
		for light in connections:
			hashmap[light] = hashmap.get(light, set())
			hashmap[light].add(initial)

	return hashmap

split_data = parseAdjacency
completed = True
raw_data = None # Not To be touched

def calculateGrid(hashmap):
	size = int(len(hashmap) ** 0.5)
	# {1: 9, 2: 90, 3: 900, 4: 682} # Frequency count of adjecency
	keymap = list(hashmap.keys())
	reverse_keymap = {keymap[i]:i for i in range(len(keymap))}

	untangled_map = [[-1 for _ in range(size)] for _ in range(size)]
	currently_used = set()
	current = 0
	while 0 <= current < size * size:
		x, y = current % size, current // size
		expected_degree = (
			(1 if x > 0 else 0)
			+ (1 if x < size - 1 else 0)
			+ (1 if y > 0 else 0)
			+ (1 if y < size - 1 else 0)
		)
		valids = set(keymap)
		for dx, dy in [(-1, 0), (0, -1)]:
			nx, ny = x + dx, y + dy
			if not (0 <= nx < size) or not (0 <= ny < size): continue
			valids.intersection_update(hashmap[keymap[untangled_map[ny][nx]]])
		valids -= set(keymap[elem] for elem in currently_used if elem != untangled_map[y][x])
		valids = {k for k in valids if len(hashmap[k]) <= expected_degree}
		valids = sorted(list(valids))
		if len(valids) == 0:
			assert untangled_map[y][x] == -1
			current -= 1
		elif untangled_map[y][x] != -1 and valids[-1] == keymap[untangled_map[y][x]]:
			currently_used.remove(untangled_map[y][x])
			untangled_map[y][x] = -1
			current -= 1
		elif untangled_map[y][x] == -1:
			nextVal = reverse_keymap[valids[0]]
			currently_used.add(nextVal)
			untangled_map[y][x] = nextVal
			current += 1
		else:
			nextVal = reverse_keymap[valids[valids.index(keymap[untangled_map[y][x]]) + 1]]
			currently_used.remove(untangled_map[y][x])
			currently_used.add(nextVal)
			untangled_map[y][x] = nextVal
			current += 1

	# Now we keymap everything
	for y in range(size):
		for x in range(size):
			untangled_map[y][x] = keymap[untangled_map[y][x]]

	return untangled_map

def part1(data):
	grid = calculateGrid(data)
	return grid[len(grid) // 2][len(grid) // 2]


def part2(data):
	grid = calculateGrid(data)

	offset_21 = complex(29-47, 59-30)
	offset_31 = complex(56-47, 35-30)

	position_1:complex = None
	position_2:complex = None
	position_3:complex = None
	position_2026:complex = None

	for y in range(len(grid)):
		for x in range(len(grid)):
			if grid[y][x] == '1': position_1 = complex(x,y)
			if grid[y][x] == '2': position_2 = complex(x,y)
			if grid[y][x] == '3': position_3 = complex(x,y)
			if grid[y][x] == '2026': position_2026 = complex(x,y)

	position_2 -= position_1
	position_3 -= position_1
	position_2026 -= position_1

	rot = complex(0, 1)
	for _ in range(4):
		if position_2 == offset_21:
			break
		position_2 *= rot
		position_3 *= rot
		position_2026 *= rot

	# 2. If position_3 still doesn't match, reflect across offset_21
	if position_3 != offset_31:
		a0 = position_2026.real
		a1 = position_2026.imag
		b0 = position_2.real
		b1 = position_2.imag
		proj = 2 * (a0 * b0 + a1 * b1) / (b0 ** 2 + b1**2)
		position_2026 = complex(proj * b0 - a0, proj * b1 - a1)

	final = complex(47,30) + position_2026
	return f"{final.real:.0f},{final.imag:.0f}"