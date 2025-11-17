import unittest
from src.diamond import print_diamond
from io import StringIO
import sys

class TestDiamond(unittest.TestCase):
    def test_diamond_height_1(self):
        expected_output = "*\n"
        captured_output = StringIO()
        sys.stdout = captured_output
        print_diamond(1)
        sys.stdout = sys.__stdout__
        self.assertEqual(captured_output.getvalue(), expected_output)

    def test_diamond_height_3(self):
        expected_output = "  *  \n *** \n*****\n *** \n  *  \n"
        captured_output = StringIO()
        sys.stdout = captured_output
        print_diamond(3)
        sys.stdout = sys.__stdout__
        self.assertEqual(captured_output.getvalue(), expected_output)

    def test_diamond_height_5(self):
        expected_output = "    *    \n   ***   \n  *****  \n ******* \n*********\n ******* \n  *****  \n   ***   \n    *    \n"
        captured_output = StringIO()
        sys.stdout = captured_output
        print_diamond(5)
        sys.stdout = sys.__stdout__
        self.assertEqual(captured_output.getvalue(), expected_output)

    def test_diamond_height_0(self):
        expected_output = ""
        captured_output = StringIO()
        sys.stdout = captured_output
        print_diamond(0)
        sys.stdout = sys.__stdout__
        self.assertEqual(captured_output.getvalue(), expected_output)

if __name__ == '__main__':
    unittest.main()