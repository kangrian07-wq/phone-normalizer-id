import unittest
from phone_normalizer_id import normalize, wa_link

class TestNormalize(unittest.TestCase):
    def test_common_shapes(self):
        for raw in ["081234567890", "+62 812-3456-7890", "6281234567890",
                    "(0812) 3456.7890", " 0812 3456 7890 "]:
            self.assertEqual(normalize(raw), "+6281234567890", raw)
    def test_wa_link(self):
        self.assertEqual(wa_link("+6281234567890"), "https://wa.me/6281234567890")
    def test_rejects_landline_and_foreign(self):
        for raw in ["0215551234", "+1 415 555 0100", "hello", "08123"]:
            with self.assertRaises(ValueError, msg=raw):
                normalize(raw)

if __name__ == "__main__":
    unittest.main()
