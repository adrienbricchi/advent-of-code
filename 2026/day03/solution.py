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
            corner_1 = matrix[y + i][x]
            corner_2 = matrix[y][x + i]
            corner_3 = matrix[y + i][x + i]
            if corner_1 + corner_2 + corner_3 == '###':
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
          for i in range(1, width - x):
            for rotation in range(0, min(width, height)):

              corner_2_x = x - rotation
              corner_2_y = y + i
              corner_3_x = x + i
              corner_3_y = y + rotation
              corner_4_x = x + i - rotation
              corner_4_y = y + i + rotation

              x_less_than_0 = corner_2_x < 0 or corner_3_x < 0 or corner_4_x < 0
              y_less_than_0 = corner_2_y < 0 or corner_3_y < 0 or corner_4_y < 0
              x_overflow = corner_2_x >= width or corner_3_x >= width or corner_4_x >= width
              y_overflow = corner_2_y >= height or corner_3_y >= height or corner_4_y >= height
              if x_less_than_0 or y_less_than_0 or x_overflow or y_overflow:
                  continue

              corner_2 = matrix[corner_2_y][corner_2_x]
              corner_3 = matrix[corner_3_y][corner_3_x]
              corner_4 = matrix[corner_4_y][corner_4_x]

              if corner_2 + corner_3 + corner_4 == '###':
                found += 1

    return found


if __name__ == "__main__":
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).with_name("input.csv")
    lines = path.read_text().splitlines()
    print("Part 1:", part1(lines))
    print("Part 2:", part2(lines))
