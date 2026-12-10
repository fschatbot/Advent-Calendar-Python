#!/usr/bin/env python
# -*- coding: utf-8 -*-

split_data = '\n\n'
completed = 1
raw_data = None # Not To be touched

def part1(data):
	counter = 1
	for region in data:
		region = region.split('\n')
		robots = [(x, y) for x in range(len(region[0])) for y in range(len(region)) if region[y][x] == '@']
		shelters = [(x, y) for x in range(len(region[0])) for y in range(len(region)) if region[y][x] == 'S']
		total = 0
		for robot in robots:
			seen = set()
			queue = [(robot, 0)]
			while queue:
				item, count = queue.pop(0)
				if item in seen: continue
				if item in shelters:
					total += count
					break
				seen.add(item)
				for dx, dy in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
					nx, ny = item[0] + dx, item[1] + dy
					if (nx, ny) in seen: continue
					if region[ny][nx] == '#': continue
					queue.append(((nx, ny), count + 1))
		counter *= total

	return counter

def part2(data):
	# TODO: Optimization: If all the robots are at a position where they all followed the same dx,dy.
	# Then apply only that and skip checking all other paths
	counter = 1
	for region in data:
		region = region.split('\n')
		robots_ini = tuple((x, y) for y in range(len(region)) for x in range(len(region[0])) if region[y][x] == '@')
		shelters = [(x, y) for y in range(len(region)) for x in range(len(region[0])) if region[y][x] == 'S']
		queue = [(robots_ini, 0)]
		seen = set()
		while queue:
			robots, count = queue.pop(0)
			if robots in seen: continue
			if all(robot == shelter for robot, shelter in zip(robots, shelters)):
				print(count, robots, len(queue), len(seen))
				counter *= count
				break
			seen.add(robots)
			for dx, dy in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
				nrobots = tuple((rx + dx, ry + dy) if region[ry+dy][rx+dx] != '#' else (rx, ry) for rx, ry in robots)
				if nrobots in seen: continue
				queue.append((nrobots, count + 1))

	return counter