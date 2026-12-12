import subprocess
import sys
import unittest
from pathlib import Path

from calculator import calculate, evaluate


class CalculatorTests(unittest.TestCase):
    def test_arithmetic(self):
        for expr, expected in [
            ("(4 * 3)/(-2 + 2 * 2)", 6),
            ("2 * -3", -6),
            ("- (2 + 3) * +4", -20),
            ("1 - - - 4", -3),
            ("8/4/2", 1),
            ("2 + 3 * 4", 14),
            ("\t.5 + 1.\n", 1.5),
            ("-" * 5000 + "4", 4),
            ("(" * 2000 + "5" + ")" * 2000, 5),
        ]:
            with self.subTest(expr=expr):
                self.assertEqual(calculate(expr), expected)
        self.assertEqual(evaluate(["-2", "*", "-3"]), 6)

    def test_reject_malformed(self):
        for expr in [
            "",
            " ",
            "+",
            "1+",
            "*2",
            "()",
            "1 2",
            "2(3)",
            "(4)5",
            "(1+2",
            "1+2)",
            "(2+)",
            "2..3",
            "1.2.3",
            "2/**2",
            "2 + ()",
        ]:
            with self.subTest(expr=expr), self.assertRaises(ValueError):
                calculate(expr)

    def test_scanner_progress_and_silent_import(self):
        check = subprocess.run(
            [sys.executable, "-c", "from calculator import calculate; calculate('2a')"],
            check=False,
            cwd=Path(__file__).parent,
            timeout=3,
            capture_output=True,
            text=True,
        )
        self.assertNotEqual(check.returncode, 0)
        self.assertIn("ValueError: Unexpected character 'a' at column 2", check.stderr)
        self.assertEqual(check.stdout, "")

    def test_zero_division(self):
        with self.assertRaises(ZeroDivisionError):
            calculate("4/(5-5)")

    def test_grouped_expressions_against_direct_arithmetic(self):
        from random import Random

        rng = Random(21)
        for _ in range(250):
            a, b, c, d = (rng.randint(-30, 30) for _ in range(4))
            expr = f"- ({a} - {b}) * {c} + {d}"
            self.assertEqual(calculate(expr), -(a - b) * c + d, expr)
