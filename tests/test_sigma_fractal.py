import math, unittest
from src.sigma_fractal import occupied_cells, exact_box_counts, box_dimension, summary, measured_box_counts

class SigmaFractalTests(unittest.TestCase):
    def test_exact_cardinality(self):
        for d in range(5):
            self.assertEqual(len(occupied_cells(d)),8**d)
    def test_grid_bounds(self):
        d=4;n=3**d
        self.assertTrue(all(0<=x<n and 0<=y<n for x,y in occupied_cells(d)))
    def test_central_third_removed(self):
        cells=set(occupied_cells(2))
        self.assertNotIn((4,4),cells)
        self.assertIn((0,0),cells)
    def test_exact_box_counts(self):
        self.assertEqual([r["boxes"] for r in exact_box_counts(5)],[1,8,64,512,4096,32768])
    def test_summary_at_both_depth_limits(self):
        self.assertIsNone(summary(0)["estimated_dimension"])
        largest = summary(6)
        self.assertEqual((largest["grid_side"], largest["occupied_cells"]), (729, 262144))
        self.assertEqual(largest["measured_box_counts"], largest["exact_box_counts"])

    def test_summary_reuses_the_measured_grid(self):
        from unittest.mock import patch
        with patch("src.sigma_fractal.occupied_cells", wraps=occupied_cells) as generate:
            summary(4)
        generate.assert_called_once_with(4)

    def test_dimension_matches_analytic_value(self):
        self.assertAlmostEqual(box_dimension(5),math.log(8)/math.log(3),places=12)
    def test_summary_consistency(self):
        s=summary(3)
        self.assertEqual(s["occupied_cells"],s["expected_cells"])
        self.assertAlmostEqual(s["estimated_dimension"],s["analytic_dimension"],places=12)
    def test_invalid_depth(self):
        for bad in (-1,7):
            with self.assertRaises(ValueError):occupied_cells(bad)
        with self.assertRaises(TypeError):occupied_cells(1.5)

    def test_independent_recursive_construction(self):
        cells={(0,0)}
        for depth in range(6):
            self.assertEqual(set(occupied_cells(depth)),cells)
            cells={(3*x+a,3*y+b) for x,y in cells for a in range(3) for b in range(3) if (a,b)!=(1,1)}
    def test_measured_aligned_counts(self):
        for depth in range(6):
            self.assertEqual(measured_box_counts(depth),exact_box_counts(depth))
        self.assertIsNone(box_dimension(0))
    def test_depth_one_measured_slope(self):
        self.assertAlmostEqual(box_dimension(1),math.log(8)/math.log(3),places=12)

if __name__=="__main__":unittest.main()
