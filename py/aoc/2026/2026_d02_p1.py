from aoc.helper import AOC

WAYPOINTS = "roygbv"

def distance(current_char, next_char):
    current_index = WAYPOINTS.index(current_char)
    next_index = WAYPOINTS.index(next_char)

    if next_index > current_index:
        return next_index - current_index

    return len(WAYPOINTS) + (next_index - current_index)


@AOC.puzzle(2026, 2, 1)
def solve():
    data = AOC.get_data().strip()

    # data = "vvvvvv"

    total_distance = 0
    current_char = "r"
    for next_char in list(data):
        d = distance(current_char, next_char)
        total_distance += d
        current_char = next_char

    print(total_distance)
    AOC.submit_answer(total_distance)


if __name__ == "__main__":
    solve()
