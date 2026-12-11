#!/usr/bin/env python
# -*- coding: utf-8 -*-

import numpy as np
from scipy.sparse.linalg import spsolve

split_data = True
completed = True
raw_data = None # Not To be touched

def part1(data):
	hashmap = {}
	for line in data:
		loc, ins = line.split(' is ')
		if ins.startswith('at'):
			x, y = ins.split(' ')[1].split(',')
			hashmap[loc] = ['at', int(x), int(y)]
		elif 'from' in ins:
			offset, loc2 = ins.split(' from ')
			dx, dy = offset.split(',')
			hashmap[loc] = ['from', int(dx), int(dy), loc2]
		elif 'between' in ins:
			loc1, loc2 = ins[8:].split(' and ')
			hashmap[loc] = ['between', loc1, loc2]

	def get_pos(location:str) -> tuple[int, int]:
		if hashmap[location][0] == 'from':
			pos = get_pos(hashmap[location][3])
			hashmap[location] = ['at', pos[0] + hashmap[location][1], pos[1] + hashmap[location][2]]
		elif hashmap[location][0] == 'between':
			pos1 = get_pos(hashmap[location][1])
			pos2 = get_pos(hashmap[location][2])
			hashmap[location] = ['at', (pos1[0] + pos2[0]) // 2, (pos1[1] + pos2[1]) // 2]
		return (hashmap[location][1], hashmap[location][2])

	return ','.join(str(x) for x in get_pos('SHOVEL'))

def part2(data):
	# First we get the amount of variables...
	variables = set()
	for line in data:
		loc, ins = line.split(' is ')
		variables.add(loc)
		if 'from' in ins:
			variables.add(ins.split(' from ')[1])
		elif 'between' in ins:
			variables.update(ins[8:].split(' and '))

	hashmap = {var: i for i, var in enumerate(variables)}

	# Now we create the matricies
	A = np.zeros((len(data), len(variables)), dtype=np.float64)
	b = np.zeros((len(data), 1), dtype=np.complex128)

	for i, line in enumerate(data):
		loc, ins = line.split(' is ')
		A[i][hashmap[loc]] = 1
		if ins.startswith('at'):
			x, y = ins.split(' ')[1].split(',')
			b[i] = complex(int(x), int(y))
		elif 'from' in ins:
			offset, loc2 = ins.split(' from ')
			dx, dy = offset.split(',')
			A[i][hashmap[loc2]] = -1
			b[i] = complex(int(dx), int(dy))
		elif 'between' in ins:
			loc1, loc2 = ins[8:].split(' and ')
			A[i][hashmap[loc1]] = -0.5
			A[i][hashmap[loc2]] = -0.5

	x = np.linalg.lstsq(A, b, rcond=None)[0]
	X = x[hashmap['X']][0]
	return f"{int(X.real)},{int(X.imag)}"
