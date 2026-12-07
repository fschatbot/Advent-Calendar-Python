#!/usr/bin/env python
# -*- coding: utf-8 -*-

split_data = True
completed = 1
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
	# Recongize that the input is defined such that
	# A is between NDSMC and B
	# A is at 0,0
	# B is at 5,0

	# We will have to refactor the approch
	...