#!/usr/bin/env python
# -*- coding: utf-8 -*-

from math import ceil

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

	return seed[pwd_start-1:pwd_start-1+pwd_len]

def part2(data):
	seed = data[0].split(': ')[1]
	pwd_start = int(data[1].split(': ')[1]) + 100_000_000_000_000
	pwd_len = int(data[2].split(': ')[1])

	# seed + N(N+1) / 2 >= pwd_start + pwd_len
	# Solving for the smallest integer N that solves this is...
	starting_len = len(seed)
	TN = ceil(((1 + 8 * (pwd_start + pwd_len - starting_len)) ** 0.5 - 1) / 2)
	offset = int(pwd_start - starting_len - TN * (TN - 1) // 2)
	N = 0
	while len(seed) < 2 * TN - 1:
		N += 1
		seed = seed + seed[N-1:N-1+N][::-1]
	
	return seed[TN-1:2*TN - 1][::-1][offset-1:offset + pwd_len-1]
