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
    def test_example_1(self):
        assert day.part1(cleandoc("""
            .##..
            .##.#
            .....
            #.##.
            ..##.
            """).splitlines()) == 2

    def test_example_2(self):
        assert day.part1(cleandoc("""
            #.#.#
            .....
            #.#.#
            .....
            #.#.#
            """).splitlines()) == 5

    def test_example_3(self):
        assert day.part1(cleandoc("""
            #####
            #####
            #####
            #####
            #####
            """).splitlines()) == 30


class TestPart2:
    def test_example_1(self):
        assert day.part2(cleandoc("""
            #...#
            .....
            .....
            .....
            #...#
            """).splitlines()) == 1

    def test_example_2(self):
        assert day.part2(cleandoc("""
            .#...
            ....#
            .....
            #....
            ...#.
            """).splitlines()) == 1

    def test_example_3(self):
        assert day.part2(cleandoc("""
            ..#..
            .....
            #...#
            .....
            ..#..
            """).splitlines()) == 1

    def test_example_4(self):
        assert day.part2(cleandoc("""
            ....#..
            .......
            #......
            .......
            ......#
            .......
            ..#....
            """).splitlines()) == 1

    def test_example_5(self):
        assert day.part2(cleandoc("""
            ..#....
            ....#..
            .#....#
            ...#...
            #....#.
            ..#....
            ....#..
            """).splitlines()) == 6

    def test_example_6(self):
        assert day.part2(cleandoc("""
            #.###
            .##.#
            ##.##
            .#.#.
            .##.#
            """).splitlines()) == 5

    def test_example_7(self):
        assert day.part2(cleandoc("""
            #######
            #######
            #######
            #######
            #######
            #######
            #######
            """).splitlines()) == 196
