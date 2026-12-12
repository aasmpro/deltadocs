from importlib.resources import files
import tomllib
import unittest

from jinja2 import Environment, FileSystemLoader

from deltadocs.config import generate
from deltadocs.runtime import prepare


class CodeColorsTests(unittest.TestCase):
    def test_independent_modes(self):
        project = prepare({'theme': {'palette': {'code': {
            'dark': 'catppuccin-mocha', 'light': 'catppuccin-latte'}}}})
        entry = project['extra']['deltadocs']['palette_entries'][0]
        self.assertEqual(entry['code']['dark']['bg'], '#1e1e2e')
        self.assertEqual(entry['code']['light']['bg'], '#eff1f5')
        self.assertEqual(entry['scheme'], 'gruvbox')

    def test_inherit_and_validation(self):
        self.assertEqual(prepare({})['extra']['deltadocs']['palette_entries'][0]['code'], {})
        for value in [False, 'missing', {'dark': 'gruvbox'}, {'dark': [], 'light': 'inherit'}]:
            with self.subTest(value=value), self.assertRaises(ValueError):
                prepare({'theme': {'palette': {'code': value}}})

    def test_component_backgrounds(self):
        keys = ('code_bg', 'code_header_bg',
                'tab_header_bg', 'table_header_bg')
        for key in keys:
            settings = {'theme': {'palette': {key: {'dark': '#123456', 'light': 'light-0'}}}}
            entry = prepare(settings)['extra']['deltadocs']['palette_entries'][0]
            self.assertEqual(entry['modes']['dark'][key], '#123456')
            self.assertEqual(entry['modes']['light'][key], 'var(--color-light-0)')
            env = Environment(loader=FileSystemLoader(str(files('deltadocs').joinpath('overrides'))))
            css = env.get_template('partials/palette.html').render(config=prepare(settings))
            variable = '--deltadocs-' + key.replace('_', '-')
            self.assertIn(f'{variable}: #123456;', css)
            self.assertIn(f'{variable}: var(--color-light-0);', css)
            for export in ('basic', 'full'):
                saved = tomllib.loads(generate(export, {'project': settings}))
                self.assertEqual(saved['theme']['palette'][key], settings['theme']['palette'][key])
            shared = prepare({'theme': {'palette': {key: '#abc'}}})
            modes = shared['extra']['deltadocs']['palette_entries'][0]['modes']
            self.assertEqual(modes['dark'][key], '#abc')
            self.assertEqual(modes['light'][key], '#abc')
            for invalid in (False, 'invalid', {'dark': '#fff'}, 'red; color: red'):
                with self.subTest(key=key, invalid=invalid), self.assertRaises(ValueError):
                    prepare({'theme': {'palette': {key: invalid}}})

    def test_header_text(self):
        for value in ('#abc', {'dark': '#123456', 'light': 'light-0'}):
            settings = {'theme': {'palette': {'header_text': value}}}
            project = prepare(settings)
            modes = project['extra']['deltadocs']['palette_entries'][0]['modes']
            expected = {'dark': '#123456', 'light': 'var(--color-light-0)'} if isinstance(value, dict) else dict.fromkeys(('dark', 'light'), '#abc')
            env = Environment(loader=FileSystemLoader(str(files('deltadocs').joinpath('overrides'))))
            css = env.get_template('partials/palette.html').render(config=project)
            for mode, color in expected.items():
                self.assertEqual(modes[mode]['header_text'], color)
                self.assertIn(f'--md-primary-bg-color: {color};', css)
                self.assertIn(f'--md-primary-bg-color--light: {color};', css)
                self.assertIn(f'background-color: {color};', css)
            self.assertIn(':is(.md-header, .md-tabs)', css)
            self.assertIn('.md-header .md-search__button::before', css)
            for export in ('basic', 'full'):
                saved = tomllib.loads(generate(export, {'project': settings}))
                self.assertEqual(saved['theme']['palette']['header_text'], dict.fromkeys(('dark', 'light'), value) if isinstance(value, str) else value)
        for value in (False, 'invalid', {'dark': '#fff'}, 'red; color: red'):
            with self.subTest(value=value), self.assertRaises(ValueError):
                prepare({'theme': {'palette': {'header_text': value}}})
        self.assertNotIn('header_text', prepare({})['extra']['deltadocs']['palette_entries'][0]['modes']['dark'])

    def test_docs_palette_override_header_text(self):
        from pathlib import Path

        overrides = Path(__file__).resolve().parents[1] / 'docs' / 'overrides'
        env = Environment(loader=FileSystemLoader(str(overrides)))
        project = prepare({'theme': {'palette': {'header_text': {
            'dark': '#123456', 'light': '#abcdef'}}}})
        css = env.get_template('partials/palette.html').render(config=project, preview_entries=[])
        self.assertIn(':is(.md-header, .md-tabs)', css)
        self.assertIn('--md-primary-bg-color: #123456;', css)
        self.assertIn('--md-primary-bg-color: #abcdef;', css)
        self.assertIn('.md-header .md-search__button::before', css)
        self.assertIn('background-color: #123456;', css)
        self.assertIn('background-color: #abcdef;', css)
