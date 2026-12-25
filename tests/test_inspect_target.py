"""Benign, stdlib-only tests; fixtures live in the approved TMPDIR."""
import importlib.util
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest import mock

SCRIPT = Path(__file__).resolve().parents[1] / 'scripts' / 'inspect_target.py'
SCRATCH = os.environ.get('TMPDIR')


class InspectTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(dir=SCRATCH)
        self.addCleanup(self.temp.cleanup)
        # macOS's standard temp parent can use /var -> /private/var.
        # The helper intentionally rejects symlink components, so pass the
        # canonical trusted fixture location rather than weakening its checks.
        self.root = Path(self.temp.name).resolve()
        self.target = self.root / '- space ; $(not-executed).bin'
        self.target.write_bytes(b'ordinary data')

    def cli(self, *args, env=None):
        return subprocess.run([sys.executable, '-B', str(SCRIPT), *map(str, args)],
                              capture_output=True, text=True, env=env)

    def load(self):
        spec = importlib.util.spec_from_file_location('inspect_target', SCRIPT)
        assert spec is not None and spec.loader is not None
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        return module

    def test_unknown_json_and_literal_absolute_argv(self):
        result = self.cli(self.target)
        self.assertEqual(result.returncode, 0, result.stderr)
        report = json.loads(result.stdout)
        self.assertEqual(set(report), {'schema_version', 'path', 'size_bytes', 'format', 'tools'})
        self.assertEqual(report['schema_version'], 1)
        self.assertEqual(report['path'], str(self.target.resolve()))
        self.assertEqual(report['size_bytes'], 13)
        self.assertEqual(report['format'], 'unknown')
        self.assertTrue(all(type(v) is bool for v in report['tools'].values()))
        self.assertEqual(result.stderr, '')

    def assert_invalid(self, paths):
        for path in paths:
            with self.subTest(path=path):
                result = self.cli(path)
                self.assertEqual(result.returncode, 2)
                self.assertEqual(result.stdout, '')
                self.assertTrue(result.stderr)
                self.assertNotIn('Traceback', result.stderr)

    def test_rejects_invalid_targets_without_traceback(self):
        self.assert_invalid((self.root / 'missing', self.root))

    def test_rejects_symlink_components(self):
        link = self.root / 'link'
        parent = self.root / 'parent'
        try:
            link.symlink_to(self.target)
            parent.symlink_to(self.root, target_is_directory=True)
        except OSError as exc:
            if os.name == 'nt' and getattr(exc, 'winerror', None) == 1314:
                self.skipTest('Windows symlink privilege unavailable; rejection test not executed')
            raise
        # Even a symlink component canceled by '..' must be rejected.
        canceled = str(parent) + '/../' + self.root.name + '/' + self.target.name
        self.assert_invalid((link, parent / self.target.name, canceled))

    def test_bounded_read_and_nofollow_open(self):
        module = self.load()
        real_read, real_open = os.read, os.open
        with mock.patch.object(module.os, 'read', wraps=real_read) as read, \
             mock.patch.object(module.os, 'open', wraps=real_open) as opened:
            module.inspect_target(self.target)
        read.assert_called_once()
        self.assertEqual(read.call_args.args[1], 32)
        if hasattr(os, 'O_NOFOLLOW'):
            self.assertTrue(opened.call_args.args[1] & os.O_NOFOLLOW)

    def test_changed_target_rejected_before_read(self):
        module = self.load()
        real_open = os.open
        replacement = self.root / 'replacement'
        replacement.write_bytes(b'replaced')
        def swap(path, flags, *args, **kwargs):
            os.replace(replacement, self.target)
            return real_open(path, flags, *args, **kwargs)
        with mock.patch.object(module.os, 'open', side_effect=swap), \
             mock.patch.object(module.os, 'read') as read:
            with self.assertRaisesRegex(ValueError, 'changed'):
                module.inspect_target(self.target)
            read.assert_not_called()

    def test_changed_target_after_read_rejected(self):
        module = self.load()
        real_read = os.read
        def mutate(fd, size):
            header = real_read(fd, size)
            self.target.write_bytes(b'changed size and contents')
            return header
        with mock.patch.object(module.os, 'read', side_effect=mutate):
            with self.assertRaisesRegex(ValueError, 'changed'):
                module.inspect_target(self.target)

    def test_windows_stat_and_fstat_ctime_can_differ(self):
        from types import SimpleNamespace
        module = self.load()
        real_fstat = os.fstat
        def windows_fstat(fd):
            info = real_fstat(fd)
            fields = ('st_dev', 'st_ino', 'st_mode', 'st_size', 'st_mtime_ns', 'st_ctime_ns')
            values = {field: getattr(info, field) for field in fields}
            values['st_ctime_ns'] += 1000000
            return SimpleNamespace(**values)
        with mock.patch.object(module, 'WINDOWS', True, create=True), \
             mock.patch.object(module.os, 'fstat', side_effect=windows_fstat):
            self.assertEqual(module.inspect_target(self.target)['format'], 'unknown')

    def test_windows_descriptor_ctime_mutation_is_rejected(self):
        from types import SimpleNamespace
        module = self.load()
        real_fstat = os.fstat
        calls = 0
        def changing_fstat(fd):
            nonlocal calls
            calls += 1
            info = real_fstat(fd)
            fields = ('st_dev', 'st_ino', 'st_mode', 'st_size', 'st_mtime_ns', 'st_ctime_ns')
            values = {field: getattr(info, field) for field in fields}
            values['st_ctime_ns'] += calls * 1000000
            return SimpleNamespace(**values)
        with mock.patch.object(module, 'WINDOWS', True), \
             mock.patch.object(module.os, 'fstat', side_effect=changing_fstat):
            with self.assertRaisesRegex(ValueError, 'changed while reading'):
                module.inspect_target(self.target)

    def test_fixed_tool_allowlist_missing_dependency(self):
        module = self.load()
        expected = ('file', 'strings', 'readelf', 'objdump', 'otool', 'dumpbin', 'zword')
        with mock.patch.object(module.shutil, 'which', return_value=None) as which:
            self.assertEqual(module.inspect_target(self.target)['tools'], dict.fromkeys(expected, False))
        self.assertEqual([call.args[0] for call in which.call_args_list], list(expected))

    def test_pretty_and_argument_errors(self):
        pretty = self.cli('--pretty', self.target)
        self.assertEqual(pretty.returncode, 0, pretty.stderr)
        self.assertIn('\n  "schema_version"', pretty.stdout)
        self.assertEqual(json.loads(pretty.stdout)['format'], 'unknown')
        for args in ((), ('--bad-option',), (self.target, 'extra')):
            result = self.cli(*args)
            self.assertEqual(result.returncode, 2)
            self.assertEqual(result.stdout, '')
            self.assertNotIn('Traceback', result.stderr)

    def test_empty_unset_tmpdir_no_working_files(self):
        original = self.target.read_bytes()
        for value in ('', None):
            env = os.environ.copy()
            if value is None:
                env.pop('TMPDIR', None)
            else:
                env['TMPDIR'] = value
            before = set(self.root.rglob('*'))
            result = subprocess.run([sys.executable, '-B', str(SCRIPT), str(self.target)],
                                    cwd=self.root, env=env, capture_output=True, text=True)
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual(set(self.root.rglob('*')), before)
            self.assertEqual(self.target.read_bytes(), original)
        module = self.load()
        # Verify the helper opens its target read-only.
        real_open = os.open
        def readonly(path, flags, *args, **kwargs):
            self.assertEqual(flags & (os.O_WRONLY | os.O_RDWR | os.O_CREAT | os.O_TRUNC), 0)
            return real_open(path, flags, *args, **kwargs)
        with mock.patch.object(module.os, 'open', side_effect=readonly):
            module.inspect_target(self.target)

    def test_magic_signatures(self):
        cases = {
            b'\x7fELF': 'ELF', b'MZ': 'PE/MZ (provisional)',
            b'\xfe\xed\xfa\xce': 'Mach-O 32-bit big-endian',
            b'\xce\xfa\xed\xfe': 'Mach-O 32-bit little-endian',
            b'\xfe\xed\xfa\xcf': 'Mach-O 64-bit big-endian',
            b'\xcf\xfa\xed\xfe': 'Mach-O 64-bit little-endian',
            b'\xca\xfe\xba\xbe': 'Mach-O fat 32-bit big-endian (provisional)',
            b'\xbe\xba\xfe\xca': 'Mach-O fat 32-bit little-endian (provisional)',
            b'\xca\xfe\xba\xbf': 'Mach-O fat 64-bit big-endian (provisional)',
            b'\xbf\xba\xfe\xca': 'Mach-O fat 64-bit little-endian (provisional)',
            b'\x00asm': 'WASM', b'PK\x03\x04': 'ZIP',
            b'PK\x05\x06': 'ZIP', b'PK\x07\x08': 'ZIP',
            b'SQLite format 3\x00': 'SQLite', b'': 'unknown', b'M': 'unknown',
        }
        module = self.load()
        for magic, expected in cases.items():
            with self.subTest(magic=magic):
                self.target.write_bytes(magic)
                self.assertEqual(module.inspect_target(self.target)['format'], expected)


if __name__ == '__main__':
    unittest.main()
