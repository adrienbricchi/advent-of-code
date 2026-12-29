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


def part1(line):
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


def part2(line):
  order = ['r', 'v', 'b', 'g', 'y', 'o']
  ordered = sorted(line, key=order.index)
  return part1(ordered)


if __name__ == "__main__":
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).with_name("input.csv")
    lines = path.read_text().splitlines()
    print("Part 1:", part1(lines[0]))
    print("Part 2:", part2(lines[0]))
