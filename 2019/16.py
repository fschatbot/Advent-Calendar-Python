#!/usr/bin/env python
# -*- coding: utf-8 -*-

split_data = False
completed = 1
raw_data = None # Not To be touched

def part1(data):
	pattern = [0, 1, 0, -1]
	output = [int(x) for x in data]

	for _ in range(1, 101):
		newOut = []
		for pos in range(1, len(output)+1): # the pos th element is being calculated
			elem = [e * pattern[((i // pos)) % 4] for i, e in enumerate(output, start=1)]
			elem = abs(sum(elem)) % 10
			# if _ == 1: print(elem, elem2, sum(elem))
			newOut.append(elem)
		
		# print(output)
		output = newOut
	
	return ''.join(str(x) for x in output[:8])

def part2(data):
	# The same trick will not work when we multiply the data a 1000 times!
	# So we will modify this and take the properties of -1, 0, 1 and to our advantage
	# Take something like [*range(n)][pos::2*pos+2] for advantage
	output = [int(x) for x in data*10000]

	for _ in range(1, 101):
		print(_)
		newOut = []
		for pos in range(len(output)):
			marks = [*range(len(output))][pos::2*pos+2]
			total = sum(sum(output[mark:mark+pos+1]) for mark in marks[::2]) - sum(sum(output[mark:mark+pos+1]) for mark in marks[1::2])
			# if _ == 1: print(marks, abs(total) % 10)
			# mult = 1
			# total = 0
			# for mark in marks:
			# 	total += mult * sum(output[mark:mark+pos+1])
			# 	mult *= -1
			
			# if _ == 1: print(total)
			
			newOut.append(abs(total) % 10)
		
		output = newOut
	
	return ''.join(str(x) for x in output[:8])
	...