from collections import Counter
import fileinput
import math

id_counts = Counter(int(line.rstrip()) for line in fileinput.input())
top3, _ = zip(*id_counts.most_common(3))
p1 = math.prod(top3)
print(f"p1: {p1}")

bottom3, _ = zip(*id_counts.most_common()[-3:])
p2 = math.prod(bottom3)
print(f"p2: {p2}")
