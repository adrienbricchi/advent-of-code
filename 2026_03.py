import re
import sys

# Paste your puzzle input into the Input tab, then press Run.
lines = sys.stdin.read().splitlines()


def parse_matrix():
    matrix = []
    for line in lines:
        line_parsed = []
        for char in line:
            if char != "\n":
                line_parsed.append(char)
        matrix.append(line_parsed)
    return matrix


def print_matrix(matrix):
    for line in matrix:
        print("".join([str(x) for x in line]))


def ints(line):
    return [int(n) for n in re.findall(r"-?\d+", line)]


def part1(lines):
    matrix = parse_matrix()
    width = len(matrix[0])
    height = len(matrix)
    print(str(width) + '/' + str(height))
    found = 0
    for y, line in enumerate(matrix):
      for x, column in enumerate(line):
        if column == '#':
          max_square_size = min(width - x, height - y)
          for i in range(1, max_square_size):
            if matrix[y + i][x] == '#' and matrix[y][x + i] == '#' and matrix[y + i][x + i] == '#':
              found += 1
    return found


def part2(lines):
    matrix = parse_matrix()
    width = len(matrix[0])
    height = len(matrix)
    print(str(width) + '/' + str(height))

    for y, row in enumerate(matrix):
      if len(row) != width:
        print(f"Line {y + 1}: {len(row)} chars (expected {width})")
  
    found = 0
    for y, line in enumerate(matrix):
      for x, column in enumerate(line):
        if column == '#':
          max_square_size = min(width - x, height - y)
          for i in range(1, max_square_size):
            for rotation in range(0, min(width - x - i, height - y - i)):
              corner_2 = matrix[y + i + rotation][x - rotation]
              corner_3 = matrix[y + rotation][x + i - rotation]
              corner_4 = matrix[y + i + rotation][x + i - rotation]
              if corner_2 + corner_3 + corner_4 == '###':
                found += 1
    return found


print("Part 1:", part1(lines))
print("Part 2:", part2(lines))
