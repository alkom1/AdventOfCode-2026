from dataclasses import dataclass
from typing import Callable

""" 4 types:
(1) acc = acc + 513
(2) acc = 1538 - acc
(3) acc = acc + 48 if acc < 460
(4) acc = 2109 - acc if acc > 1055
"""

@dataclass(frozen=True)
class Instruction:
	op: Callable[[int], int]
	cond: Callable[[int], bool]

def parse_instruction(line: str) -> Instruction:
	words = line.split()
	op = None
	cond = None
	if words[2] == "acc":
		# type 1
		op = lambda acc: acc + int(words[4])
	elif words[4] == "acc":
		# type 2
		op = lambda acc: int(words[2]) - acc
	else:
		assert False, line
	if len(words) > 5:
		if words[7] == "<":
			cond = lambda acc: acc < int(words[8])
		elif words[7] == ">":
			cond = lambda acc: acc > int(words[8])
		else:
			assert False, line
	else:
		cond = lambda _: True
	return Instruction(op, cond)

def parse_instructions(lines: list[str]) -> list[Instruction]:
	return [parse_instruction(line) for line in lines]

with open("11.in.txt", "r") as f:
	INPUT = [x.strip() for x in f.readlines()]
	INSTRUCTIONS = parse_instructions(INPUT)

def execute(instructions: list[Instruction], initial_acc: int) -> int:
	acc = initial_acc
	for instruction in instructions:
		if instruction.cond(acc):
			acc = instruction.op(acc)
	return acc

def part_one() -> int:
	return execute(INSTRUCTIONS, 2026)

if __name__ == "__main__":
	print("part one", part_one())