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
from itertools import product
from pathlib import Path

from tqdm import tqdm


def generate_regexp(command):
    pattern = r"(?:"
    for letter in command:
        pattern += r"(?:" + letter + r"|\?)"
    pattern += r")+"
    return pattern


def pad_to_multiple(text, size):
    missing_size = -len(text) % size
    return text + ("?" * missing_size)


def part1(lines):

    count = 0
    progress = tqdm(lines)
    for line in progress:
        found = False

        alphabet = set(line)
        alphabet.discard("?")
        if len(alphabet) == 0:
            alphabet = {'r'}

        for i in range(len(alphabet), len(line) + 1):
            possible_commands = ["".join(word) for word in product(alphabet, repeat=i)]
            for command in possible_commands:
                if re.fullmatch(generate_regexp(command), pad_to_multiple(line, len(command))):
                    count += len(command)
                    progress.set_postfix(count=count)
                    found = True
                    break
            if found:
                break

    return count


def part2(line):

    result = None
    for i in range(6, len(line) + 1):
        chunks = [line[start:start + i] for start in range(0, len(line), i)]

        found = True
        command = ""
        for y in range(0, i):
            letters = {chunk[y] for chunk in chunks if y < len(chunk)}
            letters.discard("?")
            if len(set(letters)) > 1:
                found = False
            elif len(letters) == 1:
                command += letters.pop()
            elif len(letters) == 0:
                command += "r"
        if found:
            result = command
            break

    # print(result)
    return len(result)


if __name__ == "__main__":
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).with_name("input.csv")
    lines = path.read_text().splitlines()
    print("Part 1:", part1(lines))
    print("Part 2:", part2("".join(lines)))
