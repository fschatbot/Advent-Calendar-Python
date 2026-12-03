#!/usr/bin/env python
# -*- coding: utf-8 -*-

split_data = False
completed = True
raw_data = None # Not To be touched

def part1(data):
	waypoints = {c: i for i, c in enumerate("roygbv")}
	distance = 0
	current = "r"
	for wp in data:
		travel = waypoints[wp] - waypoints[current]
		if travel <= 0: travel += 6
		distance += travel
		current = wp

	return distance



def part2(data):
	counter = {c: 0 for c in "roygbv"}
	for wp in data:
		counter[wp] += 1

	penalty = -1
	distance = 0
	for wp in "rvbgyo":
		freq = counter[wp]
		penalty += 1
		if freq == 0: continue
		distance += 6 * freq - penalty
		penalty = 0
	
	return distance