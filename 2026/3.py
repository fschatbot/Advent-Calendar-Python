#!/usr/bin/env python
# -*- coding: utf-8 -*-

split_data = True
completed = True
raw_data = None # Not To be touched

def part1(data):
	w, h = len(data[0]), len(data)
	squares = 0

	for x in range(w):
		for y in range(h):
			if data[y][x] == '.': continue
			for size in range(1, min(w-x, h-y)):
				if data[y][x+size] == '.': continue
				if data[y+size][x] == '.': continue
				if data[y+size][x+size] == '.': continue
				squares += 1

	return squares

def part2(data):
	w, h = len(data[0]), len(data)
	squares = 0

	for x in range(w):
		for y in range(h):
			if data[y][x] == '.': continue
			# Found the min expressions using inequalities
			for dx in range(1, min(w-x, h-y)):
				for dy in range(0, min(h-y, x+1, h-y-dx, x + dx + 1)):		
					if data[y+dy][x+dx] == '.': continue
					if data[y+dx][x-dy] == '.': continue
					if data[y+dy+dx][x+dx-dy] == '.': continue
					squares += 1
	return squares