from collections import Counter

from aoc.helper import AOC

WAYPOINTS = "roygbv"


def distance(current_char, next_char):
    current_index = WAYPOINTS.index(current_char)
    next_index = WAYPOINTS.index(next_char)

    if next_index > current_index:
        return next_index - current_index

    return len(WAYPOINTS) + (next_index - current_index)


def furthest_waypoint(waypoint, remaining: Counter) -> str:
    index = WAYPOINTS.index(waypoint)
    for offset in range(len(WAYPOINTS)):
        candidate = WAYPOINTS[(index - offset) % len(WAYPOINTS)]
        if remaining[candidate]:
            return candidate

    raise ValueError("Nothing left")


def rearrange(program: str) -> str:
    current_waypoint = "r"
    remaining = Counter(program)
    new_program = []
    for _ in range(len(program)):
        furthest = furthest_waypoint(current_waypoint, remaining)
        new_program.append(furthest)
        remaining[furthest] -= 1
        current_waypoint = furthest
    return "".join(new_program)


def total_distance(program: str) -> int:
    total = 0
    current_char = "r"
    for next_char in program:
        total += distance(current_char, next_char)
        current_char = next_char
    return total


@AOC.puzzle(2026, 2, 2)
def solve():
    data = AOC.get_data().strip()

    answer = total_distance(rearrange(data))
    print(answer)
    AOC.submit_answer(answer)


if __name__ == "__main__":
    solve()
