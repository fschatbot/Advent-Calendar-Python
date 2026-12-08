#!/usr/bin/env python
# -*- coding: utf-8 -*-

from math import sqrt

split_data = True
completed = True
raw_data = None # Not To be touched

def part1(data):
	seed = data[0].split(': ')[1]
	pwd_start = int(data[1].split(': ')[1])
	pwd_len = int(data[2].split(': ')[1])

	N = 1
	while len(seed) < pwd_start + pwd_len - 1:
		seed = seed + seed[N-1:N-1+N][::-1]
		N += 1

	# Dump the string in a new file
	open('2026/inputs/8.dump.txt', 'w').write(seed)

	return seed[pwd_start-1:pwd_start-1+pwd_len]

def part2(data):
	# Let i, starting 0, be the element you want
	# Therefore, for some N, seed + N(N-1)/2 <= i < seed + N(N+1)/2
	# N = floor((1 + sqrt(1 + 8(i - seed))) / 2)
	# Let j, starting 0, be the jth element of the Nth group
	# Thus, j = i - seed - N(N-1)/2
	# We also know that j was the string[2N - 2 - j]
	# Therefore, we can recursively set (2N - 2 - j) as are new i


	seed = data[0].split(': ')[1]
	pwd_start = int(data[1].split(': ')[1]) + 100_000_000_000_000
	pwd_len = int(data[2].split(': ')[1])

	new_string = []
	for i in range(pwd_start-1, pwd_start+pwd_len-1):
		while i >= len(seed): # The i is too high to index from the seed
			m = i - len(seed)
			N = (1+sqrt(1 + 8 * m)) // 2
			j = m - N*(N-1)/2
			i = 2*N - 2 - j
		new_string.append(seed[int(i)])

	return ''.join(new_string)