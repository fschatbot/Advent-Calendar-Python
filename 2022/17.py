#!/usr/bin/env python
# -*- coding: utf-8 -*-

split_data = False
completed = 1
raw_data = None # Not To be touched

def validMovement(grid, block, bx, by):
	if bx < 0 or bx + len(block[0]) > 7: return False # Collision with wall
	if by - len(block) < 0: return False # Collision with floor
	for y in range(len(block)):
		if by-y >= len(grid): continue
		
		if bx == 3 and by == 5: print(y)
		for x in range(len(block[0])): # Blocks are rectangles
			if block[y][x] * grid[by-y][bx+x] == 1:
				return False

	return True


def printGrid(grid):
	for line in grid[::-1]:
		print("".join("#" if x else "." for x in line))

def part1(data):
	# Literary just tetris. Annoying!!
	rocks = [
		[
			[1, 1, 1, 1]
		],
		[
			[0, 1, 0],
			[1, 1, 1],
			[0, 1, 0],
		],
		[
			[0, 0, 1],
			[0, 0, 1],
			[1, 1, 1],
		],
		[
			[1],
			[1],
			[1],
			[1]
		],
		[
			[1, 1],
			[1, 1],
		],
	]

	grid = [[1, 1, 1, 1, 1, 1, 1]] # Level 0
	jet_step = 0
	
	for blockIndex in range(2022):
		block = rocks[blockIndex % 5]
		bx = 2
		by = len(grid) + len(block) + 2

		# Now we let the block fall
		while True:
			dx = -1 if data[jet_step] == '<' else +1
			jet_step = (jet_step + 1) % len(data)
			if validMovement(grid, block, bx+dx, by):
				bx += dx
			if validMovement(grid, block, bx, by - 1):
				by -= 1
			else:
				# Now we have to merge the grid and the block...
				expansion = [[0] * 7 for _ in range(by - len(grid) + 1)]
				grid.extend(expansion)
				for y in range(len(block)):
					for x in range(len(block[0])):
						assert not (grid[by - y][bx + x] & block[y][x]) 
						grid[by - y][bx + x] |= block[y][x]

				break

	# printGrid(grid)

	return len(grid) - 1


def part2(data):
	# We need to find some sort of repeating pattern to quickly calculate the answer...
	# 1 trillion steps is a lot of steps...
	# The whole input sequence doesn't have any loops so it cannot be shrunk
	# Searching for when the spawn of block has seen jet_index of 0 also revealed nothing...

	...