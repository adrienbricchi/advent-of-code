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

from pathlib import Path

from . import solution as day


def example(n):
    return Path(__file__).with_name(f"example_{n}.csv").read_text().splitlines()


class TestPart1:
    def test_walkthrough(self):
        assert day.part1(example(1)[0]) == 16

    def test_rainbow_order(self):
        assert day.part1(example(2)[0]) == 11

    def test_reverse_rainbow_order(self):
        assert day.part1(example(3)[0]) == 30

    def test_same_colour(self):
        assert day.part1(example(4)[0]) == 35


class TestPart2:
    def test_visits_colours_in_reverse_rainbow_order(self):
        assert day.part2("roy") == day.part1("ryo")

    def test_distance(self):
        assert day.part2("roy") == 6 + 2 + 5
