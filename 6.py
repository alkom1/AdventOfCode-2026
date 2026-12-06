# they're on a grid
# they're connected to orthogonally adjacent lights
# it's basically a jigsaw puzzle, no?
# corner lights have only 2 connections
# edge lights have 3
# inner lights have 4
# by counting distance from nearest edge,
# we can determine "layer"
# and highest distance from edge is middle light
# we can also start from corner lights and result should be the same

from collections import deque
from dataclasses import dataclass

@dataclass
class Light:
	id: int
	connected: set[int]
	layer: int

LIGHTS: dict[int, Light] = {}
with open("6.in.txt", "r") as file:
	INPUT = file.readlines()

def get_light(id: int) -> Light:
	if id not in LIGHTS:
		LIGHTS[id] = Light(id, set(), -1)
	return LIGHTS[id]

for line in INPUT:
	src, right = line.strip().split("-")
	src, dst = int(src), set(int(x) for x in right.split(","))
	src_light = get_light(src)
	src_light.connected.update(dst)
	for d in dst:
		dst_light = get_light(d)
		dst_light.connected.add(src)

CORNERS = set(light.id for light in LIGHTS.values() if len(light.connected) < 3)
EDGES = set(light.id for light in LIGHTS.values() if len(light.connected) <= 3)
for l in EDGES:
	LIGHTS[l].layer = 0

def floodfill_from_edges() -> int:
	layer = 0
	current_layer = EDGES
	while current_layer:
		next_layer = set()
		for light_id in current_layer:
			light = LIGHTS[light_id]
			for neighbor_id in light.connected:
				neighbor = LIGHTS[neighbor_id]
				if neighbor.layer == -1 or neighbor.layer > layer + 1:
					neighbor.layer = layer + 1
					next_layer.add(neighbor_id)
		layer += 1
		current_layer = next_layer
	return layer - 1

highest_layer = floodfill_from_edges()
print("part one", set(light.id for light in LIGHTS.values() if light.layer == highest_layer))

# how to build a square map?
# do i need to?
# above connections give me one specific layout of all lights
# apart from rotations, reflections and translations
# but that is taken care of by given coordinates
# so can we somehow calculate the position of the light instead of building it?
# okay how to build it manually?
# square of side 41

def build_map() -> list[list[int]]:
	side = 41

	def bfs(start: int) -> dict[int, int]:
		dist = {start: 0}
		queue = deque([start])
		while queue:
			current = queue.popleft()
			for neighbor in LIGHTS[current].connected:
				if neighbor not in dist:
					dist[neighbor] = dist[current] + 1
					queue.append(neighbor)
		return dist

	corner = next(iter(CORNERS))
	dist_corner = bfs(corner)
	adjacent_corner = next(c for c in CORNERS if dist_corner[c] == side - 1)
	dist_adjacent = bfs(adjacent_corner)

	grid = [[-1] * side for _ in range(side)]
	for light_id in LIGHTS:
		x = (dist_corner[light_id] - dist_adjacent[light_id] + side - 1) // 2
		y = dist_corner[light_id] - x
		assert grid[x][y] == -1, f"collision at {x},{y}"
		grid[x][y] = light_id
	return grid

GRID = build_map()

def transform(
	x: int,
	y: int,
	side: int,
	rot: int = 0,
	flip: bool = False,
	dx: int = 0,
	dy: int = 0,
) -> tuple[int, int]:
	if flip:
		x = side - 1 - x
	for _ in range(rot % 4):
		x, y = y, side - 1 - x
	return x + dx, y + dy


def find_coordinate(light_id: int, grid: list[list[int]] = GRID, **t) -> tuple[int, int] | None:
	for x, row in enumerate(grid):
		for y, cell in enumerate(row):
			if cell == light_id:
				return transform(x, y, len(grid), **t)
	return None

# 1 -> 47,30
# 2 -> 29,59
# 3 -> 56,35

# print("1 rot90 flip", find_coordinate(1, rot=1, flip=True, dx=20, dy=26))
# print("2 rot90 flip", find_coordinate(2, rot=1, flip=True, dx=20, dy=26))
# print("3 rot90 flip", find_coordinate(3, rot=1, flip=True, dx=20, dy=26))

print("part two", find_coordinate(2026, rot=1, flip=True, dx=20, dy=26))

