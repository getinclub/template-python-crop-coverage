"""Validate literal mask and crop data before any calculation."""


def validate(mask, crops):
    if type(mask) is not tuple or type(crops) is not tuple:
        raise ValueError("mask and crops must be exact tuples")
    height = len(mask)
    if height and type(mask[0]) is not tuple:
        raise ValueError("mask rows must be exact tuples")
    width = len(mask[0]) if height else 0
    for row in mask:
        if type(row) is not tuple or len(row) != width:
            raise ValueError("mask must have rectangular exact-tuple rows")
        if any(type(cell) is not int or cell not in (0, 1) for cell in row):
            raise ValueError("mask entries must be exact binary integers")
    for crop in crops:
        if (type(crop) is not tuple or len(crop) != 4
                or any(type(coord) is not int for coord in crop)):
            raise ValueError("each crop must be a four-tuple of exact integers")
        top, left, bottom, right = crop
        if not (0 <= top <= bottom <= height and 0 <= left <= right <= width):
            raise ValueError("crop endpoints are reversed or outside the image")
    return height, width
