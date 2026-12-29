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

import math
import re
import sys
from collections import Counter
from pathlib import Path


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


if __name__ == "__main__":
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).with_name("input.csv")
    lines = path.read_text().splitlines()
    print("Part 1:", part1(lines))
    print("Part 2:", part2(lines))
