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
# 1 -> 47,30
# 2 -> 29,59
# 3 -> 56,35
# okay how to build it manually?
# square of side 41
def layer_from_coordinate(x: int, y: int) -> int:
	return min(x, y, 40 - x, 40 - y)