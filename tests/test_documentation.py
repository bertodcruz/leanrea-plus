"""Offline release contract: documentation, links and architectural regressions."""
from pathlib import Path
import re
import unittest
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]


class DocumentationTests(unittest.TestCase):
    def test_readme_core_size_matches_actual_bytes(self):
        size = (ROOT / 'SKILL.md').stat().st_size
        expected = (f'**Core size:** {size:,} bytes '
                    f'({size / 1000:.1f} KB / {size / 1024:.1f} KiB).')
        self.assertIn(expected, (ROOT / 'README.md').read_text(encoding='utf-8'),
                      'Update the README measurement whenever the core changes')

    def test_git_text_checkout_uses_lf(self):
        attributes = ROOT / '.gitattributes'
        self.assertTrue(attributes.is_file(), 'Windows checkout must not rewrite skill line endings')
        self.assertIn('* text=auto eol=lf', attributes.read_text(encoding='utf-8'))

    def test_release_documents_exist(self):
        required = ['SKILL.md', 'README.md', 'PROJECT_STATUS.md', 'CHANGELOG.md',
                    'ATTRIBUTION.md', 'CONTRIBUTING.md', 'LICENSE', 'RELEASE_NOTES.md',
                    'platforms/windows.md', 'platforms/linux.md', 'platforms/macos.md',
                    'tools/zword.md', 'tools/ghidra.md', 'workflows/electron.md',
                    'workflows/native.md', 'workflows/reporting.md']
        for name in required:
            with self.subTest(name=name):
                self.assertTrue((ROOT / name).is_file(), name)

    def test_core_size_frontmatter_and_progressive_loading(self):
        data = (ROOT / 'SKILL.md').read_bytes()
        self.assertLess(len(data), 20000, 'Use conservative decimal KB maximum')
        text = data.decode('utf-8')
        self.assertTrue(text.startswith('---\n'))
        front = text.split('---\n', 2)[1]
        self.assertRegex(front, r'(?m)^name: leanrea-plus$')
        self.assertRegex(front, r'(?m)^version: 0\.1\.0$')
        match = re.search(r'(?m)^description: (.+)$', front)
        self.assertIsNotNone(match)
        assert match is not None
        description = match.group(1)
        self.assertLessEqual(len(description), 60)
        for name in ['windows', 'linux', 'macos']:
            self.assertIn('platforms/' + name + '.md', text)
        self.assertIn('Load tool/workflow modules only', text)
        for name in ['seen', 'inferred', 'unknown']:
            self.assertIn('**' + name + '**', text)

    def test_live_document_links_resolve(self):
        # Historical upstream benchmark/skill docs are archived evidence, not release instructions.
        files = [ROOT / 'SKILL.md']
        files += list(ROOT.glob('*.md'))
        for folder in ['platforms', 'tools', 'workflows', 'scripts', 'docs']:
            files += list((ROOT / folder).rglob('*.md')) if (ROOT / folder).exists() else []
        for file in sorted(set(files)):
            text = file.read_text(encoding='utf-8')
            for dest in re.findall(r'(?<!!)\[[^\]\n]+\]\(([^)\s]+)\)', text):
                parts = urlsplit(dest)
                if parts.scheme or dest.startswith('#'):
                    continue
                target = (file.parent / unquote(parts.path)).resolve()
                with self.subTest(file=str(file.relative_to(ROOT)), link=dest):
                    self.assertTrue(target.is_relative_to(ROOT), 'Link leaves project')
                    self.assertTrue(target.exists(), 'Broken relative link')

    def test_fences_and_trailing_whitespace(self):
        files = [ROOT / 'SKILL.md']
        for folder in ['platforms', 'tools', 'workflows']:
            files += list((ROOT / folder).glob('*.md'))
        for file in files:
            text = file.read_text(encoding='utf-8')
            with self.subTest(file=file.name):
                self.assertEqual(sum(line.startswith('```') for line in text.splitlines()) % 2, 0)
                self.assertFalse(any(line.rstrip() != line for line in text.splitlines()))
                self.assertNotIn('\\|', text, 'Table escaping breaks raw command copies')

    def test_old_entrypoint_routes_to_new_core(self):
        text = (ROOT / 'leanrea/SKILL.md').read_text(encoding='utf-8')
        self.assertIn('../SKILL.md', text)
        self.assertNotIn('rm -rf', text)
        self.assertNotIn('npx -y', text)

    def test_license_and_no_active_benchmark_runner(self):
        self.assertIn('Copyright (c) 2026 AICodeKing', (ROOT / 'LICENSE').read_text())
        self.assertFalse((ROOT / 'bench').exists(), 'Unsafe historical benchmark is not active release tooling')
        self.assertFalse((ROOT / 'package.json').exists(), 'No required JS framework')


if __name__ == '__main__':
    unittest.main()
