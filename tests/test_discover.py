"""Discovery reports dated leads without changing the library."""
import datetime as dt
import json
import unittest

from scripts import discover


class DiscoveryTest(unittest.TestCase):
    def test_catalog_dates_and_routes(self):
        today = dt.date(2026, 12, 20)
        stamp = 1797724800
        rows = [{"id": "amazon/ergo-1.0", "created": stamp},
                {"id": "amazon/ergo-1.0:free", "created": stamp},
                {"id": "~amazon/latest", "created": stamp},
                {"id": "amazon/future", "created": stamp + 86400},
                {"id": "amazon/old", "created": stamp - 86400}]
        self.assertEqual(discover.catalog(json.dumps({"data": rows}), "created", today, today),
                         {("amazon", "ergo-1.0")})
        rows[0]["released"] = stamp - 86400
        self.assertFalse(discover.catalog(json.dumps({"data": rows}), "released", today, today))

    def test_changelogs(self):
        day = dt.date(2026, 12, 18)
        google = "## December 18, 2026 {#12-18-2026}\n* **New (`gemini-helium`)**\n## November 1, 2026\n`gemini-old`"
        api = "## December, 2026\n### Dec 18\nFeature · Model: gpt-live-1.2 · API: v1/live"
        self.assertEqual(discover.notes(google, "google", day, day), {("google", "gemini-helium")})
        self.assertEqual(discover.notes(api, "openai", day, day), {("openai", "gpt-live-1.2")})

    def test_empty_feed_is_a_gap(self):
        with self.assertRaises(ValueError):
            discover.catalog('{"data":[]}', "created", dt.date.today(), dt.date.today())

    def test_maker_uploads_have_their_own_dates(self):
        day = dt.date(2026, 12, 3)
        body = json.dumps([{"id": "Qwen/Qwen4-35B-A3B", "createdAt": "2026-12-03T02:45:46.000Z"}])
        self.assertEqual(discover.uploads(body, "Qwen", day, day), {("qwen", "qwen4-35b-a3b")})

    def test_missing_date_headings_do_not_report_a_clean_sweep(self):
        day = dt.date(2026, 12, 18)
        with self.assertRaises(ValueError):
            discover.notes("## December, 2026\nFeature · Model: gpt-live-1.2", "openai", day, day)

    def test_partial_failure_keeps_results_and_excludes_existing_cards(self):
        import contextlib
        import http.client
        import io
        import tempfile
        from pathlib import Path
        from unittest import mock

        today = dt.datetime.now(dt.timezone.utc)
        feed = json.dumps({"data": [{"id": name, "created": int(today.timestamp())}
                                   for name in ("amazon/ergo-1.0", "amazon/new-checkpoint")]}).encode()
        output = io.StringIO()
        errors = io.StringIO()
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        root = Path(directory.name)
        (root / "amazon").mkdir()
        (root / "amazon" / "ergo.json").write_text('{"id":"amazon.ergo-1.0"}', encoding="utf-8")
        with mock.patch.object(discover, "FEEDS", {"bad": ("https://bad", "created"),
                                                   "good": ("https://good", "created")}), \
             mock.patch.object(discover.urllib.request, "urlopen",
                               side_effect=[http.client.IncompleteRead(b""), io.BytesIO(feed)]), \
             mock.patch("sys.argv", ["discover"]), \
             contextlib.redirect_stdout(output), contextlib.redirect_stderr(errors):
            self.assertEqual(discover.main(root), 1)
        self.assertIn("UNVERIFIED bad", errors.getvalue())
        self.assertIn("amazon/new-checkpoint", output.getvalue())
        self.assertNotIn("amazon/ergo-1.0", output.getvalue())
