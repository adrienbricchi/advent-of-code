import re
import sys
import math
from collections import Counter

# Paste your puzzle input into the Input tab, then press Run.
lines = sys.stdin.read().splitlines()


def ints(line):
    """Every whole number in a line, minus signs included."""
    return [int(n) for n in re.findall(r"-?\d+", line)]


def part1(lines):
    count = Counter(lines)
    triple_commons_map = count.most_common(3)
    triple_commons = [int(i[0]) for i in triple_commons_map]
    return math.prod(triple_commons)


def part2(lines):
    count = Counter(lines)
    triple_commons_map = count.most_common()[-3:]
    triple_commons = [int(i[0]) for i in triple_commons_map]
    return math.prod(triple_commons)


print("Part 1:", part1(lines))
print("Part 2:", part2(lines))
