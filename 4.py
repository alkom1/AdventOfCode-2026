from itertools import zip_longest

with open("4.in.txt", "r") as file:
	INPUT = [line.strip() for line in file.readlines()]

def split_into_parts(s: str, n: int) -> list[str]:
	return [s[i:i+n] for i in range(0, len(s), n)]

def is_possible(parts: list[str]) -> bool:
	zipped = zip_longest(*parts, fillvalue='?')
	for group in zipped:
		known_count = len(set(c for c in group if c != '?'))
		if known_count > 1:
			return False
	return True

def solve(s: str) -> int:
	for n in range(1, len(s) + 1):
		parts = split_into_parts(s, n)
		if is_possible(parts):
			return n
	return -1 # unreachable

def part_one() -> int:
	return sum(solve(s) for s in INPUT)

# I thought I'd have to do some optimizing
# but it runs fast enough as is
def part_two() -> int:
	barcode = "".join(INPUT)
	return solve(barcode)

if __name__ == "__main__":
	print("part one", part_one())
	print("part two", part_two())