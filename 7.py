# I haven't used z3 in ages
# so for fun...

with open("7.in.txt") as file:
	INPUT = file.readlines()

from typing import cast as tcast

from z3 import * # pyright: ignore[reportWildcardImportFromLibrary]

VARMAP: dict[str, dict[str, ArithRef]] = {}
solver = Solver()

"""
HGQGNM is at 19062,14807
RC is between VSFG and PSC
BDHBH is +36,+166 from CNWFT
"""

def get_varmap(name: str) -> tuple[ArithRef, ArithRef]:
	if name not in VARMAP:
		VARMAP[name] = {"x": Real(f"{name}_x"), "y": Real(f"{name}_y")}
	return (VARMAP[name]["x"], VARMAP[name]["y"])

def extract_is_at(line: str) -> None:
	name, _, _, coords = line.strip().split(" ")
	x, y = (int(x) for x in coords.split(","))
	x_var, y_var = get_varmap(name)
	solver.add(x_var == x)
	solver.add(y_var == y)

def extract_is_between(line: str) -> None:
	name, _, _, left, _, right = line.strip().split(" ")
	left_x, left_y = get_varmap(left)
	right_x, right_y = get_varmap(right)
	x_var, y_var = get_varmap(name)
	solver.add(x_var == (tcast(ArithRef, left_x + right_x) / 2))
	solver.add(y_var == (tcast(ArithRef, left_y + right_y) / 2))

def extract_is_offset(line: str) -> None:
	name, _, offset, _, from_name = line.strip().split(" ")
	offset_x, offset_y = (int(x) for x in offset.split(","))
	from_x, from_y = get_varmap(from_name)
	x_var, y_var = get_varmap(name)
	solver.add(x_var == (from_x + offset_x))
	solver.add(y_var == (from_y + offset_y))

for line in INPUT:
	if "is at" in line:
		extract_is_at(line)
	elif "is between" in line:
		extract_is_between(line)
	elif "from" in line:
		extract_is_offset(line)
	else:
		print("unrecognized line", line)

z3_result = solver.check()
if z3_result == sat:
	model = solver.model()
	shovel_x, shovel_y = get_varmap("SHOVEL")
	x_x, x_y = get_varmap("X")
	print("part one", model[shovel_x], model[shovel_y])
	print("part two", model[x_x], model[x_y])

# nevermind I'm boring
# I looked online and apparently many people immediately
# thought of z3
# also I learnt about Gauss-Jordan
# that I could have used for day 6?