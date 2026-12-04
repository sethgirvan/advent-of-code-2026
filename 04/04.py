from typing import Optional
import fileinput

barcodes = [line.rstrip() for line in fileinput.input()]

# Compares the beginning of barcode to see if the first len(ixs) (or the
# beginning of ixs with  barcode if barcode is shorter than ixs) colors of
# barcode can be satisfied by ixs, where some characters of ixs can be still
# undecided, which will be represented by '?'s. If ixs can satisfy the beginning
# of barcode, returns ixs updated with '?'s updated as necessary to match the
# color in the corresponding position of barcode, otherwise None.
def compare_seqs(barcode: str, ixs: str) -> Optional[str]:
    newixs = ""
    for i in range(min(len(barcode), len(ixs))):
        bc = barcode[i]
        ix = ixs[i]
        if bc == ix:
            newixs += ix
        elif bc == "?":
            newixs += ix
        elif ix == "?":
            newixs += bc
        else:
            return None
    return newixs

def printable_with_num_ixs(barcode: str, num_ixs: int) -> bool:
    ixs = "?" * num_ixs
    for i in range(0, len(barcode), num_ixs):
        ixs = compare_seqs(barcode[i:], ixs)
        if ixs is None:
            return False
    return True

def ixs_to_print(barcode: str) -> int:
    for i in range(1, len(barcode)):
        if printable_with_num_ixs(barcode, i):
            return i
    return len(barcode)

p1 = sum(ixs_to_print(barcode) for barcode in barcodes)
print(f"p1: {p1}")

p2 = ixs_to_print("".join(barcodes))
print(f"p2: {p2}")
