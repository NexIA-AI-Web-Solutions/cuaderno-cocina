"""Target servings errors must talk about servings, not about free prices."""
from decimal import Decimal
import unittest

from cuaderno.domain.errors import DomainError
from cuaderno.domain.money import parse_servings


class ParseServingsTests(unittest.TestCase):
    def test_positive_servings_are_accepted(self):
        self.assertEqual(parse_servings("4"), Decimal("4"))
        self.assertEqual(parse_servings("2,5"), Decimal("2.5"))

    def test_zero_or_negative_servings_raise_invalid_servings(self):
        for value in ("0", "-4", "abc", ""):
            with self.subTest(value=value):
                with self.assertRaises(DomainError) as ctx:
                    parse_servings(value)
                self.assertEqual(ctx.exception.code, "invalid_servings")
                self.assertNotIn("gratuito", ctx.exception.message)


if __name__ == "__main__":
    unittest.main()
