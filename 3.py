with open("3.in.txt", "r") as file:
	LINES = [x.strip() for x in file.readlines()]

# convert the map to a list of lists of integers, each integer is a position of a tree
MAP: list[list[int]] = []

for line in LINES:
	MAP.append([])
	for i, c in enumerate(line):
		if c == "#":
			MAP[-1].append(i)

Point = tuple[int, int]
Square = tuple[Point, Point, Point, Point]
def get_squares(x1: int, y: int, l: int, rotations: bool) -> list[Square]:
	if not rotations:
		return [((x1, y), (x1 + l, y), (x1, y + l), (x1 + l, y + l))]
	# there are `l` rotations:
	#   top left corner is moving right
	#   top right corner is moving down
	#   bottom right corner is moving left
	#   bottom left corner is moving up
	# ... by 1-l steps, respectively
	squares: list[Square] = []
	for i in range(-l, l):
		squares.append((
			(x1 + i, y),         # top left
			(x1 + l, y + i),     # top right
			(x1 + l - i, y + l), # bottom right
			(x1, y + l - i)      # bottom left
		))
	return squares

def exists(p: Point) -> bool:
	x, y = p
	if 0 <= y < len(MAP):
		return x in MAP[y]
	return False

def main(rotations: bool = False):
	count = 0
	for y, row in enumerate(MAP):
		for x1 in row:
			for l in range(1, len(MAP)):
				squares = get_squares(x1, y, l, rotations)
				for s in squares:
					if all(exists(p) for p in s):
						count += 1
	return count

print("part one", main(False))
print("part two", main(True))