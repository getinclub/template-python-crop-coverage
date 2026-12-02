"""Compare two adjacent synthetic crops; no images, I/O beyond console output."""
from crop_coverage import count_covered

MASK = ((1, 1, 1), (1, 1, 1))
CROPS = ((0, 0, 2, 1), (0, 1, 2, 3))
EXPECTED = (2, 4)

if __name__ == "__main__":
    result = count_covered(MASK, CROPS)
    print("Two adjacent crops cover one synthetic 2-by-3 mask")
    print("Source covered pixels:", sum(map(sum, MASK)))
    print(f"Preview counts: {result}, total {sum(result)}")
    print(f"Expected counts: {EXPECTED}, total {sum(EXPECTED)}")
    print("MATCH" if result == EXPECTED else "MISMATCH: preview overcounts coverage")
