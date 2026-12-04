import unittest

from files.functions import audio_source_format


class SourceAudioFormatTests(unittest.TestCase):
    def test_selectors_are_explicit(self):
        self.assertEqual(audio_source_format("best"), "bestaudio/best")
        self.assertEqual(audio_source_format("aac_preferred"), "140/bestaudio/best")
        self.assertEqual(audio_source_format("aac_only"), "140")

    def test_unknown_preference_is_rejected(self):
        with self.assertRaises(ValueError):
            audio_source_format("opus")


if __name__ == "__main__":
    unittest.main()
