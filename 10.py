import heapq
from collections import deque
from dataclasses import dataclass
from typing import Sequence

with open("10.in.txt", "r") as f:
	INPUT = [x.split("\n") for x in f.read().strip().split("\n\n")]

BoardRepr = Sequence[Sequence[str]]
Point = tuple[int, int]

def split_subboards(board: BoardRepr) -> tuple[BoardRepr,...]:
	width = len(board[0])
	number_of_robots = sum(row.count("@") for row in board)
	subwidth = (width + number_of_robots - 1) // number_of_robots
	subboards = []
	for i in range(number_of_robots):
		subboard = []
		for row in board:
			subboard.append(row[i * subwidth - i: (i + 1) * subwidth - i])
		subboards.append(subboard)
	return tuple(subboards)

BOARDS = tuple(split_subboards(board) for board in INPUT)

def bfs_distances(grid: BoardRepr, start: Point) -> list[list[int]]:
	height = len(grid)
	width = len(grid[0])
	distances = [[-1] * width for _ in range(height)]
	sx, sy = start
	distances[sy][sx] = 0
	queue = deque([start])
	while queue:
		x, y = queue.popleft()
		for dx, dy in ((0, 1), (0, -1), (1, 0), (-1, 0)):
			nx, ny = x + dx, y + dy
			if 0 <= ny < height and 0 <= nx < width and grid[ny][nx] != "#" and distances[ny][nx] == -1:
				distances[ny][nx] = distances[y][x] + 1
				queue.append((nx, ny))
	return distances

@dataclass(frozen=True)
class Board:
	grid: BoardRepr
	shelter_position: Point
	distance_map: list[list[int]]

	def __init__(self, grid: BoardRepr) -> None:
		shelter_position = next((x, y) for y, row in enumerate(grid) for x, c in enumerate(row) if c == "S")
		grid = [[c if c != "S" else "." for c in row] for row in grid]
		grid = [[c if c != "@" else "." for c in row] for row in grid]

		object.__setattr__(self, "grid", grid)
		object.__setattr__(self, "shelter_position", shelter_position)
		object.__setattr__(self, "distance_map", bfs_distances(grid, shelter_position))

@dataclass(frozen=True)
class State:
	steps: int
	robot_positions: tuple[Point,...]
	boards: tuple[Board,...]

	def is_solved(self) -> bool:
		return all(x == y.shelter_position for x, y in zip(self.robot_positions, self.boards))

	def evaluate(self) -> int:
		return self.steps + max(
			board.distance_map[y][x] for (x, y), board in zip(self.robot_positions, self.boards)
		)

	def next_states(self) -> list["State"]:
		next_states = []
		for dx, dy in ((0, 1), (0, -1), (1, 0), (-1, 0)):
			robots = []
			for robot_position, board in zip(self.robot_positions, self.boards):
				new_x = robot_position[0] + dx
				new_y = robot_position[1] + dy
				if board.grid[new_y][new_x] != "#":
					robots.append((new_x, new_y))
				else:
					robots.append(robot_position)
			next_states.append(State(self.steps + 1, tuple(robots), self.boards))
		return next_states


def Astar(initial_state: State) -> int:
	open_set = [(initial_state.evaluate(), 0, initial_state)]
	counter = 1
	best_g = {initial_state.robot_positions: 0}

	while open_set:
		_, _, state = heapq.heappop(open_set)

		if state.is_solved():
			return state.steps

		if state.steps > best_g.get(state.robot_positions, float("inf")):
			continue

		for next_state in state.next_states():
			if next_state.steps < best_g.get(next_state.robot_positions, float("inf")):
				best_g[next_state.robot_positions] = next_state.steps
				heapq.heappush(open_set, (next_state.evaluate(), counter, next_state))
				counter += 1

	return -1

def part_one() -> int:
	total = 1
	for b in BOARDS:
		sub = 0
		for subboard in b:
			robot_positions = tuple((x, y) for y, row in enumerate(subboard) for x, c in enumerate(row) if c == "@")
			board = Board(subboard)
			initial_state = State(0, robot_positions, (board,))
			sub += Astar(initial_state)
		total *= sub
	return total

def part_two() -> int:
	total = 1
	for b in BOARDS:
		boards: list[Board] = []
		robots: list[Point] = []
		for subboard in b:
			robot_positions = next((x, y) for y, row in enumerate(subboard) for x, c in enumerate(row) if c == "@")
			board = Board(subboard)
			boards.append(board)
			robots.append(robot_positions)
		initial_state = State(0, tuple(robots), tuple(boards))
		total *= Astar(initial_state)
	return total

if __name__ == "__main__":
	print("part one", part_one())
	print("part two", part_two())