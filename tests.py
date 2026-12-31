import string
import unittest


class RTFUnicodeTests(unittest.TestCase):
    def setUp(self):
        import rtfunicode  # auto-registers  # noqa: F401

    def _compare(self, in_, out):
        self.assertEqual(in_.encode("rtfunicode"), out)

    def testPlainASCII(self):
        ascii = string.ascii_letters + string.digits
        self._compare(ascii, ascii.encode())

    def testRTFControlCodes(self):
        self._compare("\\{}", b"\\u92?\\u123?\\u125?")

    def testLatin1(self):
        self._compare("\xe0\xeb", b"\\u224?\\u235?")

    def testBMP(self):
        self._compare("\u0123\u8123", b"\\u291?\\u-32477?")

    def testBeyondBMP(self):
        # RTF 1.9.1 (Word 2007), page 115 states that surrogate pairs are
        # supported in math text-run groups; experimentation with Word shows
        # they can exist outside of these too.
        self._compare("\U00010196", b"\\u-10240?\\u-8810?")
        self._compare("\U00020000", b"\\u-10176?\\u-9216?")
        self._compare("\U0010ffff", b"\\u-9217?\\u-8193?")

    def testSurrogatePair(self):
        self._compare("\ud83d\ude00", b"\\u-10179?\\u-8704?")

    def testUnpairedSurrogates(self):
        for char in ("\ud83d", "\ude00"):
            with self.assertRaises(UnicodeEncodeError):
                char.encode("rtfunicode")


if __name__ == "__main__":
    unittest.main()
