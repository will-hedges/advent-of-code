#!/usr/bin/env python3
# dial.py - TODO


class Dial:
    def __init__(self):
        self.pos = 50
        return

    def turn(self, direction, clicks):
        # flag for passing zero on part 2
        passed_zero = False

        if direction == "L":
            res = self.pos - clicks
            if res == 0:
                self.pos = 0
                passed_zero = True
            elif res < 0:
                # adding a negative number
                self.pos = 100 + res
                passed_zero = True
            else:
                self.pos -= clicks

        elif direction == "R":
            res = self.pos + clicks
            if res == 100:
                self.pos = 0
                passed_zero = True
            elif res > 100:
                self.pos = res % 99
                passed_zero = True
            else:
                self.pos += clicks

        return passed_zero
