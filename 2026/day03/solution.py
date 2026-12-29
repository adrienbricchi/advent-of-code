#
# Advent of Code
# Copyright (C) 2024-2026 Adrien BRICCHI
#
# This program is free software: you can redistribute it and/or modify
# it under the terms of the GNU Affero General Public License as
# published by the Free Software Foundation, either version 3 of the
# License, or (at your option) any later version.
#
# This program is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
# GNU Affero General Public License for more details.
#
# You should have received a copy of the GNU Affero General Public License
# along with this program.  If not, see <https://www.gnu.org/licenses/>.
#
# SPDX-License-Identifier: AGPL-3.0-or-later
#

import re
import sys
from pathlib import Path


def parse_matrix(lines):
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
    matrix = parse_matrix(lines)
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
    matrix = parse_matrix(lines)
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


if __name__ == "__main__":
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).with_name("input.csv")
    lines = path.read_text().splitlines()
    print("Part 1:", part1(lines))
    print("Part 2:", part2(lines))
