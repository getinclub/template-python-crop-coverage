import unittest
from crop_coverage import count_covered as count
from monitor import MASK, CROPS, EXPECTED


class CropTests(unittest.TestCase):
    def check(self, mask, crops, expected):
        actual = count(mask, crops)
        self.assertIs(type(actual), tuple)
        self.assertTrue(actual == expected, (actual[:8], expected[:8], len(actual), len(expected)))
        for item in actual:
            self.assertIs(type(item), int)

    def test_incident(self):
        self.check(MASK, CROPS, EXPECTED)

    def test_adjacent_vertical_partition(self):
        self.check(((1,1),(1,1),(1,1)), ((0,0,1,2),(1,0,3,2)), (2,4))

    def test_zero_by_zero(self):
        self.check((), (), ())
        self.check((), ((0,0,0,0),)*2, (0,0))

    def test_nonempty_zero_width(self):
        self.check(((),(),()), ((0,0,3,0),(3,0,3,0),(1,0,2,0)), (0,0,0))

    def test_zero_area_interior_and_at_corner(self):
        self.check(MASK, ((1,1,1,3),(0,2,2,2),(2,3,2,3)), (0,0,0))

    def test_full_mask_and_final_pixel(self):
        self.check(((1,0,1),(0,1,1)), ((0,0,2,3),(1,2,2,3)), (4,1))

    def test_zeros_only(self):
        self.check(((0,0,0),(0,0,0)), CROPS, (0,0))

    def test_every_interior_and_corner_pixel(self):
        mask = ((1,0,1),(0,1,0),(1,1,0))
        crops = tuple((r,c,r+1,c+1) for r in range(3) for c in range(3))
        self.check(mask, crops, (1,0,1,0,1,0,1,1,0))

    def test_nonsquare_asymmetry(self):
        mask = ((1,0,1,0),(0,1,0,1))
        self.check(mask, ((0,2,1,4),(1,1,2,3),(0,1,1,4)), (1,1,1))

    def test_order_and_repeated_crops(self):
        self.check(MASK, (CROPS[1],CROPS[0],CROPS[1],(0,0,2,3)), (4,2,4,6))

    def test_overlaps_independently(self):
        self.check(MASK, ((0,0,2,2),(0,1,2,3)), (4,4))

    def test_subtract_and_restore_overlap(self):
        self.check(((1,1,1),(1,1,1),(1,1,1)), ((1,1,2,2),(1,1,3,3)), (1,4))

    def test_multiquery_large_mask(self):
        size = 256
        mask = ((1,) * size,) * size
        crop = (2,4,size-1,size-2)
        self.check(mask, (crop,)*4000, (((size-3)*(size-6)),)*4000)

    def test_tall_zero_width(self):
        self.check(((),)*5000, ((0,0,5000,0),)*2000, (0,)*2000)

    def test_no_queries_does_not_skip_validation(self):
        self.check(MASK, (), ())
        with self.assertRaises(ValueError):
            count(((1,), ()), ())

    def test_invalid_mask_and_cells(self):
        class TupleChild(tuple):
            pass
        class IntChild(int):
            pass
        for bad in (None, [], "1", TupleChild(((1,),)), (None,), ([1],), (TupleChild((1,)),),
                    ((1,),()), ((1,),(0,0)), ((True,),), ((1.0,),), ((-1,),), ((2,),), ((IntChild(1),),)):
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                count(bad, ())

    def test_invalid_crop_endpoints_and_types(self):
        class IntChild(int):
            pass
        class TupleChild(tuple):
            pass
        for bad in (None, [], ((0,0,1),), ([0,0,1,1],), (TupleChild((0,0,1,1)),),
                    ((True,0,1,1),), ((0,0,1.,1),), ((0,0,1,IntChild(1)),),
                    ((-1,0,1,1),), ((0,0,3,1),), ((0,0,1,4),),
                    ((1,0,0,1),), ((0,2,1,1),), ((2,3,3,3),), ((0,4,0,4),)):
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                count(MASK, bad)

    def test_invalid_empty_mask_crop_and_late_invalid(self):
        with self.assertRaises(ValueError):
            count((), ((0,0,0,1),))
        with self.assertRaises(ValueError):
            count(MASK, (CROPS[0], (3,0,3,1)))

    def test_isolation_and_input_immutability(self):
        self.check(MASK, CROPS, EXPECTED)
        self.check(((0,),), ((0,0,1,1),), (0,))
        self.check(MASK, CROPS, EXPECTED)
        self.assertEqual(MASK, ((1,1,1),(1,1,1)))
        self.assertEqual(CROPS, ((0,0,2,1),(0,1,2,3)))


if __name__ == "__main__":
    unittest.main()
