from aoc.helper import AOC

from collections import Counter
from math import prod


@AOC.puzzle(2026, 1, 1)
def solve():
    data = AOC.get_data().strip().splitlines()

#     data = """57
# 57
# 55
# 57
# 76
# 78
# 57
# 45
# 43
# 78
# 43
# 76
# 43
# 78
# 57
# 45
# 57
# 76
# 43
# 43
# 76""".splitlines()

    counts = dict(Counter(data))
    sorted_counts = sorted(counts.items(), key=lambda x: x[1], reverse=True)
    sorted_nums = [int(x) for x, _ in sorted_counts]
    ans = sorted_nums[0] * sorted_nums[1] * sorted_nums[2]
    print(ans)
    AOC.submit_answer(ans)


if __name__ == "__main__":
    solve()
