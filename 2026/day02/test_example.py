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

from . import solution as day


class TestPart1:
    def test_walkthrough(self):
        assert day.part1("obbvb") == 16

    def test_rainbow_order(self):
        assert day.part1("roygbv") == 11

    def test_reverse_rainbow_order(self):
        assert day.part1("vbgyor") == 30

    def test_same_colour(self):
        assert day.part1("vvvvvv") == 35
