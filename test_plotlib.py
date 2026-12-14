import unittest
from unittest.mock import MagicMock

import plotlib


class TestPlotLib(unittest.TestCase):
    def test_custom_plot_renders_clean_svg_strings(self):
        parser = MagicMock()
        plot = plotlib.CustomPlot(parser)
        vals = [(float(i), float(i * 2)) for i in range(10)]
        svg = plot.produce_plot(vals, xlabel="x", ylabel="y")

        self.assertIsInstance(svg, str)
        self.assertIn("<svg", svg)
        self.assertNotIn(">b'", svg)

    def test_mpl_plot_closes_figure(self):
        if not plotlib.USE_MPL:
            self.skipTest("matplotlib is not installed")

        parser = MagicMock()
        plot = plotlib.MPLPlot(parser)
        vals = [(0.0, 0.0), (1.0, 1.0), (2.0, 4.0)]

        before = len(plotlib.pylab.get_fignums())
        svg = plot.produce_plot(vals, xlabel="x", ylabel="f(x)")
        after = len(plotlib.pylab.get_fignums())

        self.assertIn("<svg", svg)
        self.assertEqual(before, after)


if __name__ == "__main__":
    unittest.main()
