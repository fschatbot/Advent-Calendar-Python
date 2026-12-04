#!/usr/bin/env python
# -*- coding: utf-8 -*-

split_data = True
completed = True
raw_data = None # Not To be touched

def part1(data):
	counter = 0

	for line in data:
		unique = set()
		hashmap = {}
		for i, char in enumerate(line):
			if char == '?': continue
			unique.add(char)
			hashmap[i] = char

		for length in range(max(len(unique), 1), len(line)+1):
			possible_code = [""] * length # Figuring out the code that works
			for index, char in hashmap.items():
				index %= length
				if possible_code[index] == "":
					possible_code[index] = char
				if possible_code[index] != char:
					break # An instruction of this size cannot exist!
			else:
				# We did not break. The length was valid and we have a possible instruction length
				counter += length
				break

	return counter


def part2(data):
	data = ''.join(data) # Remove the newlines!
	
	unique = set()
	hashmap = {}
	for i, char in enumerate(data):
		if char == '?': continue
		unique.add(char)
		hashmap[i] = char

	for length in range(max(len(unique), 1), len(data)+1):
		possible_code = [""] * length # Figuring out the code that works
		for index, char in hashmap.items():
			index %= length
			if possible_code[index] == "":
				possible_code[index] = char
			if possible_code[index] != char:
				break # An instruction of this size cannot exist!
		else:
			# We did not break. The length was valid and we have a possible instruction length
			return length