#!/usr/bin/env python
# -*- coding: utf-8 -*-

split_data = True
completed = True
raw_data = None # Not To be touched

def part1(data:list):
	data = [(i, int(x)) for i, x in enumerate(data)]

	for i in range(len(data)):
		for j, (index, mover) in enumerate(data):
			if index != i: continue
			data.pop(j)
			newI = (j + mover) % len(data)
			data.insert(newI, (index, mover))
			break
		else:
			print("Impossible state!!")
	
	start = -1
	for j, (_, val) in enumerate(data):
		if val == 0:
			start = j
			break

	return data[(start + 1000) % len(data)][1] + data[(start + 2000) % len(data)][1] + data[(start + 3000) % len(data)][1]


def part2(data):
	
	data = [(i, 811589153 * int(x)) for i, x in enumerate(data)]

	for _ in range(10):
		for i in range(len(data)):
			for j, (index, mover) in enumerate(data):
				if index != i: continue
				data.pop(j)
				newI = (j + mover) % len(data)
				data.insert(newI, (index, mover))
				break
			else:
				print("Impossible state!!")
	
	start = -1
	for j, (_, val) in enumerate(data):
		if val == 0:
			start = j
			break

	return data[(start + 1000) % len(data)][1] + data[(start + 2000) % len(data)][1] + data[(start + 3000) % len(data)][1]