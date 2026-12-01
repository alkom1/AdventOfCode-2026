from collections import Counter
from math import prod

with open("1.in.txt", "r") as file:
	LINES = [int(x) for x in file.readlines()]

top_three = (item for item, _ in Counter(LINES).most_common(3))
print("part one", prod(top_three))

bottom_three = (item for item, _ in Counter(LINES).most_common()[-3:])
print("part two", prod(bottom_three))