import fileinput

map = [line.rstrip() for line in fileinput.input()]

# To avoid double-counting squares, from a given tree only look for squares
# where the current tree is the top left corner of the square (ie the square
# forms down and to the right from the current tree).
p1 = 0
for i, row in enumerate(map[:-1]):
    for j, tile in enumerate(row[:-1]):
        if tile == '#':
            for k, rtile in enumerate(row[j+1:j+len(map)-i]):
                k += 1
                if rtile == '#' and map[i+k][j] == '#' and map[i+k][j+k] == '#':
                    p1 += 1
print(f"p1: {p1}")

p2 = 0
for i, row in enumerate(map[:-1]):
    for j, tile in enumerate(row[:-1]):
        if tile == '#':
            # To avoid double-counting squares, from any given tree only look
            # for squares where the current tree is at the top of the square,
            # and if the square is aligned with the grid like in p1, it must be
            # the top left corner. eg from any given tree first look for trees
            # that are down and to the right from the current tree
            # ( map[i+down][j+right] ) (including straight to the right, but not
            # straight down, because if we can form a square travelling straight
            # down and then counterclockwise, we will already have counted it
            # when examining a square to the left of the current).
            #
            # Then check for trees at the other vertices of the square formed by
            # travelling counterclockwise at 90 degree angles
            # ( map[i+down+right][j+right-down] followed by
            # map[i+right][j-down] ).
            for right in range(1, min(len(row)-j, len(map)-i)):
                for down in range(0, min(j+1, len(map)-i-right)):
                    if (map[i+down][j+right] == '#'
                        and map[i+right][j-down] == '#'
                            and map[i+down+right][j+right-down] == '#'):
                        p2 += 1
print(f"p2: {p2}")
