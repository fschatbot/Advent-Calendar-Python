#!/usr/bin/env python
# -*- coding: utf-8 -*-

split_data = True
completed = True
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
	candidates = [(2026, 2026)] # An inclusive range: [A, B] in math notation
	for line in data[::-1]:
		data = line.split(' = ')[1].split(' ')
		new_candidates = []
		for cS, cE in candidates:
			old_cS = cS - int(data[2]) if data[1] == '+' else int(data[0]) - cS
			old_cE = cE - int(data[2]) if data[1] == '+' else int(data[0]) - cE
			old_cS, old_cE = min(old_cS, old_cE), max(old_cS, old_cE)
			if len(data) == 3: # No if statement
				new_candidates.append((old_cS, old_cE))
			else: # We have a if statement...
				# If the old_acc satisfies the if statement, the old_acc is valid candidate
				# If the old_acc doesn't satisfy the if statement, the old_acc is invalid candidate
				# If the acc satisfies the if statement, then the candidate is an invalid candidate
				# If the acc doesn't satisfy the if statement, then candidate is a valid candidate
				op, num = data[5], int(data[6])
				if op == '>':
					new_candidates.append((max(old_cS, num+1), old_cE))
					new_candidates.append((cS, min(cE, num)))
				if op == '<':
					new_candidates.append((old_cS, min(old_cE, num-1)))
					new_candidates.append((max(cS, num), cE))
		# Now we fix the set...
		new_candidates = sorted(list(new_candidates), key=lambda x: x[0])
		new_ranges = []
		for cS, cE in new_candidates:
			if cS > cE : continue
			pS, pE = new_ranges[-1] if len(new_ranges) > 0 else (float('inf'), float('inf'))
			if cS <= pE + 1 and cE >= pS-1:
				new_ranges[-1] = (min(cS, pS), max(cE, pE))
			else:
				new_ranges.append((cS, cE))
		candidates = new_ranges
	return sum(cE - cS + 1 for cS, cE in candidates)