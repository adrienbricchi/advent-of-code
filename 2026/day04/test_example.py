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

from inspect import cleandoc

from . import solution as day


class TestPart1:
    def test_example(self):
        assert day.part1(cleandoc("""
            rgbrgbrgbr
            ?rv
            o??v???y
            ??bg?v??
            ??b?????
            ???
            """).splitlines()) == 16

    def test_repeated_pattern(self):
        assert day.part1(["rgbrgbrgbr"]) == 3

    def test_one_illegible_colour(self):
        assert day.part1(["?rv"]) == 2

    def test_five_instructions(self):
        assert day.part1(["o??v???y"]) == 5

    def test_four_instructions(self):
        assert day.part1(["??bg?v??"]) == 4

    def test_single_known_colour(self):
        assert day.part1(["??b?????"]) == 1

    def test_fully_illegible(self):
        assert day.part1(["???"]) == 1


class TestPart2:
    def test_example(self):
        assert day.part2(cleandoc("""
            rro??
            ?g
            ?g???
            ??r?????
            ??g?
            ??
            yy?v?o
            ???v
            b?g??
            ?y??v?or
            ????r?o
            ??
            ?????
            ?r??v?r
            """).splitlines()) == 16

    def test_repeated_pattern(self):
        assert day.part2(["rgbrgbrgbr"]) == 3

    def test_repeated_pattern_split_across_lines(self):
        assert day.part2(["rgb", "rg", "brgbr"]) == 3

    def test_one_illegible_colour(self):
        assert day.part2(["?rv"]) == 2

    def test_five_instructions(self):
        assert day.part2(["o??v???y"]) == 5

    def test_five_instructions_split_across_lines(self):
        assert day.part2(["o??", "v???y"]) == 5

    def test_four_instructions(self):
        assert day.part2(["??bg?v??"]) == 4

    def test_single_known_colour(self):
        assert day.part2(["??b?????"]) == 1

    def test_fully_illegible(self):
        assert day.part2(["???"]) == 1

    def test_fully_illegible_split_across_lines(self):
        assert day.part2(["?", "??"]) == 1
