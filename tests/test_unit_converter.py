import unittest
from unit_converter import convert

class UnitConverterTests(unittest.TestCase):
    def test_length(self):
        self.assertAlmostEqual(convert(2, "length", "km", "m"), 2000)
    def test_weight(self):
        self.assertAlmostEqual(convert(1, "weight", "kg", "g"), 1000)
    def test_temperature(self):
        self.assertAlmostEqual(convert(0, "temperature", "C", "F"), 32)
    def test_kelvin(self):
        self.assertAlmostEqual(convert(0, "temperature", "C", "K"), 273.15)
    def test_absolute_zero_boundaries(self):
        self.assertAlmostEqual(
            convert(-273.15, "temperature", "C", "K"), 0, places=7
        )
        self.assertAlmostEqual(
            convert(-459.67, "temperature", "F", "K"), 0, places=7
        )
        self.assertAlmostEqual(
            convert(0, "temperature", "K", "C"), -273.15
        )

    def test_below_absolute_zero(self):
        for value, unit in [
            (-273.1501, "C"),
            (-459.6701, "F"),
            (-0.0001, "K"),
        ]:
            with self.subTest(value=value, unit=unit):
                with self.assertRaises(ValueError):
                    convert(value, "temperature", unit, "C")
    def test_area(self):
        self.assertAlmostEqual(convert(1, "area", "km2", "m2"), 1000000)
    def test_volume(self):
        self.assertAlmostEqual(convert(1, "volume", "l", "ml"), 1000)
    def test_speed(self):
        self.assertAlmostEqual(convert(36, "speed", "km/h", "m/s"), 10)
    def test_time(self):
        self.assertAlmostEqual(convert(2, "time", "h", "min"), 120)
    def test_data(self):
        self.assertAlmostEqual(convert(1, "data", "KiB", "B"), 1024)
    def test_bad_unit(self):
        with self.assertRaises(ValueError):
            convert(1, "length", "km", "lightyear")
    def test_bad_category(self):
        with self.assertRaises(ValueError):
            convert(1, "unknown", "a", "b")
    def test_infinity(self):
        with self.assertRaises(ValueError):
            convert(float("inf"), "length", "m", "km")


    def test_pressure(self):
        self.assertAlmostEqual(convert(1, "pressure", "bar", "Pa"), 100000)

    def test_energy(self):
        self.assertAlmostEqual(convert(1, "energy", "kWh", "J"), 3600000)

    def test_power(self):
        self.assertAlmostEqual(convert(1, "power", "kW", "W"), 1000)

    def test_angle(self):
        self.assertAlmostEqual(
            convert(180, "angle", "degree", "radian"), 3.141592653589793
        )

    def test_new_category_invalid_units(self):
        cases = [
            ("pressure", "bar", "invalid"),
            ("energy", "J", "invalid"),
            ("power", "W", "invalid"),
            ("angle", "degree", "invalid"),
        ]
        for category, from_unit, to_unit in cases:
            with self.subTest(category=category):
                with self.assertRaises(ValueError):
                    convert(1, category, from_unit, to_unit)

    def test_new_categories_reject_infinity(self):
        for category, unit in [
            ("pressure", "Pa"),
            ("energy", "J"),
            ("power", "W"),
            ("angle", "radian"),
        ]:
            with self.subTest(category=category):
                with self.assertRaises(ValueError):
                    convert(float("inf"), category, unit, unit)


if __name__ == "__main__":
    unittest.main()
