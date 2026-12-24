import re
import sys

# Paste your puzzle input into the Input tab, then press Run.
lines = sys.stdin.read().splitlines()

roygbv = {
  'r': 0,
  'o': 1,
  'y': 2,
  'g': 3,
  'b': 4,
  'v': 5
}

def ints(line):
    """Every whole number in a line, minus signs included."""
    return [int(n) for n in re.findall(r"-?\d+", line)]


def part1(lines):
  line = lines[0]
  distance = 0
  previous = 0
  for i in line:
    target = roygbv[i]
    if target <= previous:
      target += 6
    target -= previous
    previous = roygbv[i]
    distance += target
  return distance


def part2(lines):
    return sum(sum(ints(line)) for line in lines)


print("Part 1:", part1(lines))
print("Part 2:", part2(lines))
