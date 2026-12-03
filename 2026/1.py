#!/usr/bin/env python
# -*- coding: utf-8 -*-

split_data = True
completed = True
raw_data = None # Not To be touched

def part1(data):
	hashmap = {}
	for value in data:
		value = int(value)
		hashmap[value] = hashmap.get(value, 0) + 1

	sortedIDs = sorted(hashmap.items(), key=lambda x: x[1], reverse=True)
	return sortedIDs[0][0] * sortedIDs[1][0] * sortedIDs[2][0]

def part2(data):
	hashmap = {}
	for value in data:
		value = int(value)
		hashmap[value] = hashmap.get(value, 0) + 1

	sortedIDs = sorted(hashmap.items(), key=lambda x: x[1])
	return sortedIDs[0][0] * sortedIDs[1][0] * sortedIDs[2][0]