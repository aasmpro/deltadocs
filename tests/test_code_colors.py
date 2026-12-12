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
