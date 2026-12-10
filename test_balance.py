import csv
from io import StringIO
from pathlib import Path
import unittest

from ion_balance import summarize


class ChargeBalanceTests(unittest.TestCase):
    def test_examples(self):
        with Path(__file__).with_name("samples.csv").open(newline="") as stream:
            rows = list(summarize(stream))
        self.assertEqual([row[4] for row in rows], ["0.0000", "0.0000", "33.3333", ""])
        self.assertEqual(rows[1][2:4], ["2.000000", "2.000000"])
        self.assertEqual(rows[-1][3:], ["", "", "missing_charge_group"])

    def test_zero_and_absent(self):
        text = "sample,ion,mg_l\na,Cl,35.45\na,Na,0\nb,CO3,0\nb,Ca,0\nc,Cl,0\n"
        a, b, c = summarize(StringIO(text))
        self.assertEqual(a[4], "-100.0000")
        self.assertEqual(b[4:], ["", "zero_total"])
        self.assertEqual(c[2:], ["", "0.000000", "", "missing_charge_group"])

    def test_rejects_ambiguous_inputs(self):
        for body in ["a,NO3-N,1", "a,Ca,NaN", "a,Na,-1", "a,Na,<1",
                     "a,K,1\na,K,2", "a,Cl,", "a,Cl", "a,Mg,3,4"]:
            with self.subTest(body=body), self.assertRaises(ValueError):
                list(summarize(StringIO("sample,ion,mg_l\n" + body)))


if __name__ == "__main__":
    unittest.main()
