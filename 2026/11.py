#!/usr/bin/env python
# -*- coding: utf-8 -*-

split_data = True
completed = 1
raw_data = None # Not To be touched

NaN = float('NaN')

def part1(data):
	acc = 2026
	for line in data:
		data = line.split(' = ')[1].split(' if acc ')
		new_acc = NaN
		if data[0].startswith('acc'):
			# acc + X
			new_acc = acc + int(data[0].split(' + ')[1])
		else:
			# X - acc
			new_acc = int(data[0].split(' - ')[0]) - acc

		if len(data) > 1:
			if data[1][0] == '<' and acc < int(data[1][2:]):
				acc = new_acc
			elif data[1][0] == '>' and acc > int(data[1][2:]):
				acc = new_acc
		else:
			acc = new_acc

	return acc

def does_satisfy(acc, op, num):
	return acc < int(num) if op == '<' else acc > int(num)

def part2(data):
	# TODO: We could optimize this by sorting the candidates
	# The trick is to go in reverse...
	candidates = set([(2026)])
	for index, line in enumerate(data[::-1]):
		data = line.split(' = ')[1].split(' ')
		new_candidates = set()
		for candidate in candidates:
			old_acc = candidate - int(data[2]) if data[1] == '+' else int(data[0]) - candidate
			if len(data) == 3: # No if statement
				new_candidates.add(old_acc)
			else: # We have a if statement...
				# If the old_acc satisfies the if statement, the old_acc is valid candidate
				# If the old_acc doesn't satisfy the if statement, the old_acc is invalid candidate
				# If the candaidate satisfies the if statement, then the candidate is an invalid candidate
				# If the candidate doesn't satisfy the if statement, then candidate is a valid candidate
				if does_satisfy(old_acc, data[5], data[6]):
					new_candidates.add(old_acc)
				if not does_satisfy(candidate, data[5], data[6]):
					new_candidates.add(candidate)
		candidates = new_candidates
	return len(candidates)