import re
import unittest

import plotlib


def x_axis_labels(svg):
    # (x position, text) of each label on the x axis row (y = 0.93 * 250)
    found = re.findall(r'<text x="([-\d.]+)" y="([-\d.]+)">([^<]*)</text>',
                       svg)
    return [(float(x), t) for x, y, t in found if abs(float(y) - 232.5) < 0.01]


class TestCustomPlot(unittest.TestCase):

    def plot(self, vals):
        return plotlib.CustomPlot(None).produce_plot(vals, xlabel='x',
                                                     ylabel='y')

    def test_many_points(self):
        vals = [(-1 + i * 0.02, -1 + i * 0.02) for i in range(101)]
        svg = self.plot(vals)
        self.assertNotIn("b'", svg)
        labels = x_axis_labels(svg)
        self.assertEqual(labels[0][1], '-1')
        self.assertEqual(labels[-1][1], '1')
        for x, _ in labels:
            self.assertTrue(0 <= x <= 250, labels)

    def test_two_points(self):
        # The label step is 0 here; this used to loop forever.
        svg = self.plot([(0.0, 0.0), (1.0, 1.0)])
        self.assertEqual([t for _, t in x_axis_labels(svg)], ['0', '1'])

    def test_single_point(self):
        svg = self.plot([(2.0, 3.0)])
        self.assertEqual([t for _, t in x_axis_labels(svg)], ['2'])


if __name__ == '__main__':
    unittest.main()
