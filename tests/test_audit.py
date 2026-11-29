import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from urn_validation_claim_audit.audit import audit, claims, evidence, prose
from urn_validation_claim_audit.phrases import URNVALIDATION, NOURNVALIDATION, GENERIC_NAMES


class AuditTests(unittest.TestCase):
    def test_phrase_lists(self):
        self.assertEqual((len(URNVALIDATION), len(NOURNVALIDATION), len(GENERIC_NAMES)), (50, 24, 24))
        for group in (URNVALIDATION, NOURNVALIDATION, GENERIC_NAMES):
            self.assertEqual(len(group), len(set(group)))
        self.assertFalse(set(URNVALIDATION) & set(NOURNVALIDATION))
        self.assertTrue(all(any(y in n for y in URNVALIDATION) for n in NOURNVALIDATION))
        readme = (Path(__file__).resolve().parents[1] / 'README.md').read_text()
        self.assertTrue(all(x in readme for x in URNVALIDATION + NOURNVALIDATION))
        self.assertEqual(claims(prose(readme)), (False, False))

    def test_claims_and_fences(self):
        for phrase in URNVALIDATION:
            self.assertTrue(claims(phrase)[0], phrase)
        for phrase in NOURNVALIDATION:
            self.assertEqual(claims(phrase), (False, True), phrase)
        self.assertEqual(claims(prose('```\nvalidate urn\n```\n\n`validate urn`')), (True, False))
        self.assertEqual(claims(prose('~~~\nvalidate urn\n~~~')), (False, False))

    def test_library_routes(self):
        for source in ('from idutils import is_urn\nis_urn(x)', 'from idutils import is_urn as pred\npred(x)', 'import idutils as iu\niu.is_urn(x)', 'import idutils\nidutils.is_urn(x)'):
            self.assertTrue(evidence(source), source)
        for source in ('is_urn(x)', 'obj.is_urn(x)', 'from idutils import is_urn\ndef is_urn(x): pass\nis_urn(x)', 'import idutils\nidutils = obj\nidutils.is_urn(x)'):
            self.assertFalse(evidence(source), source)

    def test_generic_routes(self):
        for name in GENERIC_NAMES:
            self.assertTrue(evidence('obj.' + name + '(x)'), name)
            self.assertTrue(evidence('from pkg import ' + name + ' as f\nf(x)'), name)
            self.assertFalse(evidence(name + '(x)'), name)
        self.assertTrue(evidence('obj = factory()\nobj.urn_checker(x)'))
        for name in ('urn', 'is_urn', 'to_url', 'detect_identifier_schemes', 'normalize_pid', 'normalize_urn', 'urn_regexp'):
            self.assertFalse(evidence('obj.' + name + '(x)'), name)

    def test_non_evidence_and_findings(self):
        for source in ('import idutils\nidutils.normalize_urn(x)', 'import idutils\nidutils.normalize_pid(x, "urn")', 'import idutils\nidutils.to_url(x, "urn")', 'import idutils\nidutils.detect_identifier_schemes(x)', 'import idutils\nidutils.is_handle(x)', 'import idutils\nidutils.is_isbn(x)', 'import re\nre.match("urn", x)', 'import validators\nvalidators.url(x)', 'import stdnum\nstdnum.isbn.validate(x)', '"validate urn" # obj.validate_urn(x)', 'import subprocess\nsubprocess.run(["urn-checker"])', 'def broken(:'):
            self.assertFalse(evidence(source), source)
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            (root / 'README.md').write_text('validate urn')
            self.assertEqual(audit(root)['findings'][0]['severity'], 'HIGH')
            (root / 'tests').mkdir()
            (root / 'tests/test_x.py').write_text('import idutils\nidutils.is_urn(x)')
            self.assertEqual(audit(root)['findings'][0]['severity'], 'MEDIUM')
            (root / 'app.py').write_text('import idutils\nidutils.is_urn(x)')
            self.assertFalse(audit(root)['findings'])
            (root / 'README.md').write_text('does not validate urn')
            self.assertEqual(audit(root)['findings'][0]['severity'], 'HIGH')
            (root / 'app.py').unlink()
            self.assertFalse(audit(root)['findings'])

    def test_cli(self):
        def run(*args):
            return subprocess.run([sys.executable, '-m', 'urn_validation_claim_audit', *args], text=True, capture_output=True)
        self.assertEqual(run('--version').stdout.strip(), '0.1.0')
        self.assertEqual(run('audit', '/not/a/real/path').returncode, 1)
        self.assertEqual(run('audit', '--bad').returncode, 1)
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            (root / 'README.md').write_text('validate urn')
            self.assertEqual(run('audit', d).returncode, 2)
            self.assertTrue(json.loads(run('audit', d, '--json').stdout)['findings'])
            self.assertEqual(run('audit', d, '--ignore', 'README').returncode, 0)
            (root / 'test_x.py').write_text('import idutils\nidutils.is_urn(x)')
            self.assertEqual(run('audit', d).returncode, 0)
            self.assertEqual(run('audit', d, '--fail-on', 'medium').returncode, 2)
            self.assertIn('Documents:', run('audit', d, '--verbose').stdout)
        self.assertEqual(run('audit', str(Path(__file__).resolve().parents[1])).returncode, 0)


if __name__ == '__main__':
    unittest.main()
