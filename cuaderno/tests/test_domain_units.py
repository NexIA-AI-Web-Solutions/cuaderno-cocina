"""Decilitres and centilitres come from recipes migrated from 777 Menús (e.g. «1 dl Aceite»)."""
from decimal import Decimal
import unittest

from cuaderno.domain.costing import line_cost
from cuaderno.domain.units import canonical_unit, convert_quantity


class SpanishVolumeUnitTests(unittest.TestCase):
    def test_decilitre_and_centilitre_aliases_are_recognised(self):
        for name in ("dl", "dL", "DL", "decilitro", "decilitros"):
            self.assertEqual(canonical_unit(name), "dl")
        for name in ("cl", "cL", "centilitro", "centilitros"):
            self.assertEqual(canonical_unit(name), "cl")

    def test_decilitre_converts_to_litres_and_millilitres(self):
        # 1 dl = 100 mL = 0.1 L (hand-computed)
        self.assertEqual(convert_quantity("1", "dl", "ml"), Decimal("100"))
        self.assertEqual(convert_quantity("1", "dl", "l"), Decimal("0.1"))
        self.assertEqual(convert_quantity("2.5", "dl", "l"), Decimal("0.25"))

    def test_centilitre_converts_to_litres(self):
        # 33 cl = 330 mL = 0.33 L
        self.assertEqual(convert_quantity("33", "cl", "ml"), Decimal("330"))
        self.assertEqual(convert_quantity("33", "cl", "l"), Decimal("0.33"))

    def test_oil_priced_per_litre_used_in_decilitres(self):
        # Receta 54 de la migración: aceite a 8,67 €/L, se usa 1 dl → 0,867 €
        result = line_cost("8.67", "1", "l", "1", "dl")
        self.assertEqual(result.status, "complete")
        self.assertEqual(result.unrounded, Decimal("0.867"))


if __name__ == "__main__":
    unittest.main()
