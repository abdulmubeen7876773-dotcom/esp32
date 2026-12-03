"""An editorial scope can retain historical RSS dates without retaining stale copy."""
import sys
import unittest
from pathlib import Path
from types import SimpleNamespace
import json

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'tools'))
from build_scope import preserve_feed_pub_date, generate_scope


class ScopedFeedDateTests(unittest.TestCase):
    def test_new_title_and_description_with_original_publication_record(self):
        old = '<item><title>Old</title><pubDate>Mon, 29 Jun 2026 12:00:00 GMT</pubDate></item>'
        new = '<item><title>Reviewed</title><description>Correct circuit</description><pubDate>Thu, 03 Dec 2026 12:00:00 GMT</pubDate></item>'
        expected = new.replace('Thu, 03 Dec 2026', 'Mon, 29 Jun 2026')
        self.assertEqual(preserve_feed_pub_date(old, new), expected)
        self.assertEqual(preserve_feed_pub_date(expected, expected), expected)

    def test_missing_empty_or_duplicate_dates_are_not_silently_invented(self):
        good = '<item><pubDate>Mon, 29 Jun 2026 12:00:00 GMT</pubDate></item>'
        for bad in ['<item/>', '<item><pubDate></pubDate></item>', good + good]:
            for old, new in [(bad, good), (good, bad)]:
                with self.subTest(old=old, new=new), self.assertRaises(ValueError):
                    preserve_feed_pub_date(old, new)

    def test_invalid_opt_in_scope_fails_before_generation(self):
        for scope in [
            dict(guides=[], projects=['a'], categories=[], project_lastmods=True, preserve_feed_dates=False),
            dict(guides=[], projects=[], categories=[], project_lastmods=True, preserve_feed_dates=True),
            dict(guides=['a'], projects=['b'], categories=[], project_lastmods=True, preserve_feed_dates=True),
            dict(guides=[], projects=['a'], categories=[], preserve_feed_dates=True),
        ]:
            manifest = SimpleNamespace(read_text=lambda **_: json.dumps(scope))
            with self.subTest(scope=scope), self.assertRaises(ValueError):
                generate_scope(manifest)


if __name__ == '__main__':
    unittest.main()
