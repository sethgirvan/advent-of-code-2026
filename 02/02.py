from collections import Counter
import fileinput

color_idx = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}

program_idxs = [color_idx[c] for c in next(fileinput.input()).rstrip()]
p1 = 0
curr_color_idx = 0
for color_idx in program_idxs:
    step = (color_idx - curr_color_idx - 1) % 6 + 1
    p1 += step
    curr_color_idx = color_idx
print(f"p1: {p1}")

color_counts = Counter(program_idxs)
curr_color_idx = 0
p2 = 6 * color_counts.get(0, 0)
for color_idx in reversed(range(1, 6)):
    count = color_counts.get(color_idx, 0)
    if count > 0:
        p2 += (color_idx - curr_color_idx) % 6
        p2 += 6 * (count - 1)
        curr_color_idx = color_idx
print(f"p2: {p2}")
