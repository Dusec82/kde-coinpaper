import json
from pathlib import Path
import sys
import tempfile
import time
import unittest
from unittest.mock import patch
from xml.etree import ElementTree
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "package/contents"))
import worker


class WallpaperTest(unittest.TestCase):
    def setUp(self):
        cache = tempfile.TemporaryDirectory()
        self.addCleanup(cache.cleanup)
        self.directory = Path(cache.name)
        self.start = int(time.time()) // 300 * 300
        self.rows = [[self.start - i*300, 1, 5, 2, 4, 8] for i in range(288)]

    def poll(self, symbol="BTC", read_only=False):
        return worker.poll(self.directory, symbol, "24H", read_only)

    @patch.object(worker.quotes, "candles")
    def test_two_displays(self, candles):
        candles.return_value = self.rows
        self.assertIsNone(self.poll(read_only=True)["snapshot"])
        candles.assert_not_called()
        first = self.poll()
        self.assertEqual(first["snapshot"]["symbol"], "BTC")
        self.assertEqual(first, self.poll())
        self.assertEqual(first, self.poll(read_only=True))
        self.assertEqual(candles.call_count, 1)
        self.assertEqual(self.poll("ETH")["snapshot"]["symbol"], "ETH")
        self.assertEqual(candles.call_count, 2)

    @patch.object(worker.quotes, "candles")
    def test_disconnect_and_retry(self, candles):
        candles.return_value = self.rows
        first = self.poll()
        with patch.object(time, "time", return_value=self.start + 400):
            candles.side_effect = TimeoutError
            failed = self.poll()
            self.assertTrue(failed["failed"])
            self.assertEqual(first["snapshot"], failed["snapshot"])
        self.assertEqual(self.poll(), failed)
        self.assertEqual(candles.call_count, 4)
        candles.side_effect = None
        with patch.object(time, "time", return_value=self.start + 420):
            self.assertFalse(self.poll()["failed"])
        self.assertEqual(candles.call_count, 5)

    @patch.object(worker.quotes, "refresh")
    def test_clock_hint_shared_with_cache_and_cleared(self, refresh):
        refresh.side_effect = worker.quotes.ClockSkewError()
        first = self.poll()
        self.assertEqual(first, dict(snapshot=None, failed=True, clockSkew=True))
        self.assertEqual(self.poll(), first)
        refresh.assert_called_once()
        cached = dict(worker.quotes.snapshot(self.rows, self.start), symbol="BTC")
        worker.quotes.publish(self.directory/"btc.json", cached)
        self.assertEqual(self.poll(), dict(first, snapshot=cached))
        self.assertNotIn("clockSkew", self.poll(read_only=True))
        refresh.side_effect = TimeoutError()
        self.assertNotIn("clockSkew", self.poll("ETH"))
        refresh.side_effect = None
        refresh.return_value = cached
        with patch.object(time, "time", return_value=time.time() + 61):
            self.assertEqual(self.poll(), dict(snapshot=cached, failed=False))

    def test_invalid_key(self):
        for symbol in ("../BTC", "DOGE", ""):
            with self.assertRaises(ValueError):
                self.poll(symbol)

    def test_package(self):
        package = ROOT/"package"
        plugin = json.loads((package/"metadata.json").read_text())
        self.assertEqual(plugin["KPackageStructure"], "Plasma/Wallpaper")
        info = plugin["KPlugin"]
        config = ElementTree.parse(package/"contents/config/main.xml")
        with ZipFile(ROOT/"dist"/(info["Id"]+"-"+info["Version"]+".zip")) as archive:
            self.assertIsNone(archive.testzip())
            for name in archive.namelist():
                self.assertEqual(archive.read(name), (package/name).read_bytes())
            controls = archive.read("contents/ui/config.qml").decode()
            option = config.find(".//{*}entry[@name='CenterQuoteTime']")
            self.assertEqual(option.attrib["type"], "Bool")
            self.assertEqual(option.findtext("{*}default"), "false")
            self.assertIn("centerQuoteTime: root.configuration.CenterQuoteTime",
                          archive.read("contents/ui/main.qml").decode())
            for entry in config.findall(".//{*}entry"):
                self.assertIn("cfg_"+entry.attrib["name"], controls)
            for name in ("data/cities.db", "data/NOTICE.md", "data/SunCalc-LICENSE.txt",
                         "LICENSE", "Stage.qml", "aurora.frag.qsb", "curtains.frag.qsb"):
                self.assertIn("contents/core/"+name, archive.namelist())
