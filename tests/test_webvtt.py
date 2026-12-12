import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from render_video import write_webvtt


class WebCaptionTests(unittest.TestCase):
    def test_timing_text_and_entities(self):
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / "captions.vtt"
            write_webvtt(path, [dict(start=0.25, end=1.5, en="<one> & two", ipa="/tu/", zh="二")])
            self.assertEqual(path.read_text(encoding="utf-8"),
                             "WEBVTT\n\n00:00:00.250 --> 00:00:01.500\n&lt;one&gt; &amp; two\n/tu/\n二\n\n")
