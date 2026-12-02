from collections import Counter


with open("2.in.txt", "r") as file:
	INPUT = file.read().strip()

# roygbv...
"""
r: x % 6 + 0
o: x % 6 + 1
y: x % 6 + 2
g: x % 6 + 3
b: x % 6 + 4
v: x % 6 + 5
"""

LETTER_TO_MOD = {
	"r": 0,
	"o": 1,
	"y": 2,
	"g": 3,
	"b": 4,
	"v": 5
}

position = 0

for next_waypoint in INPUT:
	m = LETTER_TO_MOD[next_waypoint]
	c = position % 6
	delta = (m - c) % 6
	delta = delta if delta > 0 else delta + 6
	position += delta

print("part one", position)

counter = Counter(INPUT)
dist = counter.total() * 6 # best move is always to go the same color
dist = dist - 5 # five times we have to go one less because we're switching to different color
print("part two", dist)