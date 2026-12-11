from dataclasses import dataclass
from typing import Literal

""" 4 types:
(1) acc = acc + 513
(2) acc = 1538 - acc
(3) acc = acc + 48 if acc < 460
(4) acc = 2109 - acc if acc > 1055
"""

# I also implemented z3 based solution
# but it was too slow
# in the end, dealing with ranges was easier than I expected

Range = tuple[int|float, int|float]

@dataclass(frozen=True)
class Instruction:
	op: tuple[Literal["A+X"]|Literal["X-A"], int]
	cond: None|tuple[Literal["<"]|Literal[">"], int]

def parse_instruction(line: str) -> Instruction:
	words = line.split()
	op = None
	cond = None
	if words[2] == "acc":
		# type 1
		op = ("A+X", int(words[4]))
	elif words[4] == "acc":
		# type 2
		op = ("X-A", int(words[2]))
	else:
		assert False, line
	if len(words) > 5:
		if words[7] == "<":
			cond = ("<", int(words[8]))
		elif words[7] == ">":
			cond = (">", int(words[8]))
		else:
			assert False, line
	return Instruction(op, cond)

def parse_instructions(lines: list[str]) -> list[Instruction]:
	return [parse_instruction(line) for line in lines]

with open("11.in.txt", "r") as f:
	INPUT = [x.strip() for x in f.readlines()]
INSTRUCTIONS = parse_instructions(INPUT) # type: ignore

def intersect_ranges(s: list[Range], r: Range) -> list[Range]:
	"""Intersect each range in s with r, discarding empty intersections."""
	r_low, r_high = r
	return [
		(low, high)
		for start, end in s
		if (low := max(start, r_low)) <= (high := min(end, r_high))
	]

def combine_ranges(r: list[Range]) -> list[Range]:
	"""Sort ranges and merge overlapping or adjacent inclusive ranges."""
	if not r:
		return []

	sorted_ranges = sorted(r)
	combined = [sorted_ranges[0]]
	for start, end in sorted_ranges[1:]:
		last_start, last_end = combined[-1]
		if start <= last_end + 1:
			combined[-1] = (last_start, max(last_end, end))
		else:
			combined.append((start, end))
	return combined

def apply_ApX_to_all(ranges: list[Range], X: int) -> list[Range]:
	"""Apply the operation acc = acc + X to all ranges."""
	return [(l + X, h + X) for l, h in ranges]

def apply_XmA_to_all(ranges: list[Range], A: int) -> list[Range]:
	"""Apply the operation acc = A - acc to all ranges."""
	return [(A - h, A - l) for l, h in ranges]

def part_two() -> int:
	target: list[Range] = [(2026,2026)]

	for instruction in reversed(INSTRUCTIONS):
		if instruction.cond is None:
			if instruction.op[0] == "A+X":
				target = apply_ApX_to_all(target, -instruction.op[1])
			elif instruction.op[0] == "X-A":
				target = apply_XmA_to_all(target, instruction.op[1])
		else:
			cond_op, cond_val = instruction.cond
			if cond_op == "<":
				false_condition = (cond_val, float("inf"))
				true_condition = (-float("inf"), cond_val - 1)
			else:
				false_condition = (-float("inf"), cond_val)
				true_condition = (cond_val + 1, float("inf"))
			first_half = intersect_ranges(target, false_condition)
			if instruction.op[0] == "A+X":
				second_half = intersect_ranges(apply_ApX_to_all(target, -instruction.op[1]), true_condition)
			else:
				second_half = intersect_ranges(apply_XmA_to_all(target, instruction.op[1]), true_condition)
			target = combine_ranges(first_half + second_half)

	return count_values(target)

def count_values(ranges: list[Range]) -> int:
	"""Count the total number of integer values in the given ranges."""
	return sum(high - low + 1 for low, high in ranges) # type: ignore



if __name__ == "__main__":
	print("part two", part_two())