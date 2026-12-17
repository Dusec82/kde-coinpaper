import json
from pathlib import Path
import shutil
import tempfile
import unittest
from unittest.mock import patch

import delivery


class DeliveryTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        root = Path(tmp.name)
        core = root/'core'
        lock = root/'core.lock'
        shutil.copytree(delivery.CORE, core)
        shutil.copyfile(delivery.LOCK, lock)
        for key, path in [('CORE', core), ('LOCK', lock)]:
            active = patch.object(delivery, key, path)
            active.start()
            self.addCleanup(active.stop)
        delivery.check()

    def test_strict_pin(self):
        tag, sha = delivery.pinned()
        for bad in ['develop', '../v1', '--help', 'v1.0', 'v1.0.0\n']:
            with self.assertRaises(ValueError):
                delivery.validate(bad, sha)
        for bad in [sha[:7], sha.upper(), sha + '0']:
            with self.assertRaises(ValueError):
                delivery.validate(tag, bad)

    def test_extra_file(self):
        (delivery.CORE/'notes.txt').touch()
        with self.assertRaises(ValueError):
            delivery.check()

    def test_missing_license(self):
        (delivery.CORE/'data/SunCalc-LICENSE.txt').unlink()
        with self.assertRaises(ValueError):
            delivery.check()

    def test_symlink(self):
        (delivery.CORE/'alias').symlink_to('Stage.qml')
        with self.assertRaises(ValueError):
            delivery.check()

    def test_rewritten_hash(self):
        path = delivery.CORE/'Stage.qml'
        path.write_bytes(b'modified')
        origin = delivery.CORE/'origin.json'
        info = json.loads(origin.read_bytes())
        info['files']['Stage.qml'] = delivery.sha(path.read_bytes())
        origin.write_bytes(delivery.encode(info))
        with self.assertRaises(ValueError):
            delivery.check()

    def test_failed_install_restores_original(self):
        old = delivery.contents()
        old_lock = delivery.LOCK.read_bytes()
        with patch.object(delivery, 'verify'), patch.object(delivery, 'snapshot', return_value=old):
            with self.assertRaises(ValueError):
                delivery.update('.', 'v9.9.9', 'f'*40)
        self.assertEqual(delivery.contents(), old)
        self.assertEqual(delivery.LOCK.read_bytes(), old_lock)
