import fileinput
import functools
import sys

buttons = [b[1:-1] for b in next(fileinput.input()).split()]

def apply_button(num: int, button: str) -> int:
    if button == "bksp":
        return num // 10
    if button == "oct":
        return int("{0:o}".format(num))
    if button[0] == "*":
        return num * int(button[1:])
    if button[0] == "/":
        return num // int(button[1:])

    ops = button.split("->")
    if len(ops) == 2:
        a, b = ops
        return int(str(num).replace(a, b))

    return 10**len(button) * num + int(button)

@functools.cache
def reachable_nums(current: int, presses: int) -> set[int]:
    if presses == 0:
        return {current}

    return {current}.union(*[reachable_nums(apply_button(current, button), presses - 1) for button in buttons])

p1 = sum(reachable_nums(0, 3))
print(f"p1: {p1}")

def reachable_nums_p2(current: int, reachable: set[int]):
    if current > 9999 or current in reachable:
        return
    reachable.add(current)
    for button in buttons:
        reachable_nums_p2(apply_button(current, button), reachable)

# Needed to avoid hitting maximum recursion limit for part 2
sys.setrecursionlimit(10000)

p2_reachable = set()
reachable_nums_p2(0, p2_reachable)
p2 = sum(p2_reachable)
print(f"p2: {p2}")
