# hardcoding ftw
# for part one I'm doing basic brute force solution
# generate the whole string and see what happens
# part two will probably require some smarter approach

from math import isqrt

SEED = "ntrhmspb"
PASS_START = 1383 - 1 # 1-indexed on the website
PASS_LENGTH = 16

def generate_password(seed: str, length: int) -> str:
	password = seed
	n = 1
	while len(password) < length:
		snippet = password[n-1:n+n-1]
		password = password + snippet[::-1]
		n += 1
	return password

def part_one() -> str: 
	return generate_password(SEED, PASS_START + PASS_LENGTH)[PASS_START:PASS_START + PASS_LENGTH]

def part_two() -> str:
	start = 100000000000000 + PASS_START
	password = ""
	for i in range(start, start + PASS_LENGTH):
		password += get_read_position_clamped_to_seed(i)
	return password

def get_read_position_clamped_to_seed(i: int) -> str:
	p = i
	while p >= len(SEED):
		p = get_read_position_for_index(p)
	return SEED[p]

def get_read_position_for_index(i: int) -> int:
	m = i - len(SEED)
	n = (isqrt(8 * m + 1) - 1) // 2 + 1
	place_start = len(SEED) + n * (n - 1) // 2
	return 2 * n - 2 - (i - place_start)

if __name__ == "__main__":
	print("part one", part_one())
	print("part two", part_two())