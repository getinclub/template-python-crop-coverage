"""Report covered pixels for exact axis-aligned crops of a binary mask."""
from contract import validate


def count_covered(mask, crops):
    height, width = validate(mask, crops)
    prefix = [[0] * (width + 1) for _ in range(height + 1)]
    for i, row in enumerate(mask, 1):
        row_total = 0
        for j, cell in enumerate(row, 1):
            row_total += cell
            prefix[i][j] = prefix[i-1][j] + row_total

    result = []
    for top, left, bottom, right in crops:
        if top == bottom or left == right:
            result.append(0)
            continue
        bottom = min(bottom + 1, height)
        right = min(right + 1, width)
        count = (prefix[bottom][right] - prefix[top][right]
                 - prefix[bottom][left] + prefix[top][left])
        result.append(count)
    return tuple(result)
