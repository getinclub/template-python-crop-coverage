# The Crop Check That Overcounted

A synthetic image preflight checks two nonoverlapping crops that together cover a binary mask. The preview reports eight covered pixels across the two crops, even though the source mask contains only six. Repair the local measurement, not the mask or the requested crops.

Edit only `count_covered` in `crop_coverage.py`. Preserve the validator, monitor and unit tests. Use Python 3.11+ standard library only.

```sh
python monitor.py
python -m unittest discover -v
```

The monitor is informational; unit tests are the local acceptance gate. Open a PR against main with the before/after evidence.

## Exact API

`count_covered(mask, crops) -> tuple[int, ...]`

- Both inputs are exact built-in tuples. Each mask row is an exact built-in tuple and all rows have the same width. Every cell is an exact built-in int equal to 0 (uncovered) or 1 (covered). Booleans and subclasses are not accepted.
- `()` is a 0-by-0 mask. A nonempty tuple of empty rows (for example `((), ())`) has height greater than zero and width zero.
- Each crop is an exact four-tuple `(top, left, bottom, right)` of exact built-in ints. Coordinates are row first and column second, with the origin at the top-left. Require `0 <= top <= bottom <= height` and `0 <= left <= right <= width`. Bottom and right are exclusive; the covered indices are `top <= row < bottom` and `left <= column < right`.
- Preserve crop order and repeated crops. Count each crop independently, even if callers intentionally overlap them. Equal vertical or horizontal endpoints yield zero. No clipping, coordinate swapping, or implicit casting. Validate the entire mask and every crop, even if there are no queries or a crop would yield zero. Invalid input raises `ValueError`; its message and precedence are unspecified.
- Return an exact built-in tuple of exact nonnegative built-in ints. Do not mutate arguments or retain results across calls.
- The implementation must use O(H×W + H + Q + 1) time and space including results, where H, W and Q are height, width and number of crops. In particular, do not scan each region or sort/deduplicate queries. The `+ H` accounts for rectangular masks with zero width.
- This is local arithmetic over synthetic binary masks, not image I/O, actual product behavior or a production VFX integration.

Adjacent half-open crops sharing a coordinate do not share a pixel. A partition of the whole mask guarantees that the sum of its per-crop counts equals the mask total. Equality alone does not prove a partition.
