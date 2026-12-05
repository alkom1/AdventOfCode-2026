from collections import deque
from dataclasses import dataclass
from typing import Callable

@dataclass(frozen=True)
class Operation:
	name: str
	op: Callable[[int], int]

# normally I open the file and parse it
# but this time I think it'll be easier
# to just hardcode the operations
# [*5] [*6] [1] [oct] [0->8] [bksp] [7] [/3] [1->9]

OPERATIONS = [
	Operation(name="[*5]",   op=lambda x: x * 5),
	Operation(name="[*6]",   op=lambda x: x * 6),
	Operation(name="[1]",    op=lambda x: x * 10 + 1),
	Operation(name="[oct]",  op=lambda x: int(oct(x)[2:])),
	Operation(name="[0->8]", op=lambda x: int(str(x).replace("0", "8"))),
	Operation(name="[bksp]", op=lambda x: x // 10),
	Operation(name="[7]",    op=lambda x: x * 10 + 7),
	Operation(name="[/3]",   op=lambda x: x // 3),
	Operation(name="[1->9]", op=lambda x: int(str(x).replace("1", "9"))),
]

def part_one() -> int:
	reachable = {0}

	def search(current: int, depth: int) -> None:
		if depth == 0:
			return
		for op in OPERATIONS:
			next_value = op.op(current)
			reachable.add(next_value)
			search(next_value, depth - 1)

	search(0, 3)
	return sum(reachable)

def part_two() -> int:
	reachable = {0}
	queue = deque([0])
	while queue:
		current = queue.popleft()
		for op in OPERATIONS:
			next_value = op.op(current)
			if current == next_value:
				continue
			if next_value >= 10_000:
				continue
			if next_value in reachable:
				continue
			reachable.add(next_value)
			queue.append(next_value)

	return sum(reachable)

if __name__ == "__main__":
	print("part one", part_one())
	print("part two", part_two())