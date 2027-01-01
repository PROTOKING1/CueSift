import unittest
from pathlib import Path
from cuesift import convert

sample = Path(__file__).with_name('sample.vtt').read_text(encoding='utf8')


class Conversion(unittest.TestCase):
    def test_rolling(self):
        self.assertEqual(convert(sample, True), 'Слышишь шаги?\nОни за дверью.\n')

    def test_default(self):
        self.assertEqual(convert(sample).count('шаги'), 2)

    def test_gap(self):
        self.assertEqual(convert(sample.replace('01.500', '02.500'), True).count('шаги'), 2)

    def test_srt(self):
        self.assertEqual(convert('\ufeff1\r\n00:00:00,000 --> 00:00:02,000\r\n<i>A &amp; B</i>', times=True),
                         '[00:00:00,000] A & B\n')

    def test_invalid(self):
        for data in ('', 'bad', '00:03.000 --> 00:01.000\nx'):
            with self.assertRaises(ValueError):
                convert(data)
