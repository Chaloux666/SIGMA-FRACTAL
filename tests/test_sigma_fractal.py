import math, unittest
from src.sigma_fractal import occupied_cells, exact_box_counts, box_dimension, summary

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

if __name__=="__main__":unittest.main()
