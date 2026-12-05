#!/usr/bin/env python
# -*- coding: utf-8 -*-

split_data = ' '
completed = True
raw_data = None # Not To be touched

def modify(number:int, btn:str) -> int:
	if btn == "[bksp]":
		return number // 10
	elif btn == "[oct]":
		return int(f"{number:o}")
	elif btn[1] == "*":
		return number * int(btn[2:-1])
	elif btn[1] == "/":
		return number // int(btn[2:-1])
	elif btn[2] == '-':
		return int(str(number).replace(btn[1], btn[4]))
	else:
		return number * 10 + int(btn[1:-1])

def part1(data):
	candidates = set()
	for op1 in data:
		for op2 in data:
			for op3 in data:
				candidates.add(modify(modify(modify(0, op1), op2), op3))

	return sum(candidates)

def part2(data):
	seen = set()
	queue = [0]
	while queue:
		elem = queue.pop(0)
		for op in data:
			newNum = modify(elem, op)
			if newNum in seen: continue
			if newNum // 1e4 > 0: continue
			seen.add(newNum)
			queue.append(newNum)

	return sum(seen)