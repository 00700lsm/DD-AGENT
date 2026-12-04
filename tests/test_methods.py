import json
import tempfile
import unittest
from pathlib import Path

from ddagent.methods import validate_method_bundle, validate_method_contract
from ddagent.bootstrap import initialize, verify


class MethodContractTests(unittest.TestCase):
    def test_all_method_contracts_are_valid(self):
        root = Path(__file__).resolve().parents[1] / 'ddagent/templates/methods'
        self.assertEqual(validate_method_bundle(root), [])

    def test_duplicate_stage_and_invalid_verification_are_rejected(self):
        path = Path(__file__).resolve().parents[1] / 'ddagent/templates/methods/bdd/method.json'
        contract = json.loads(path.read_text(encoding='utf-8'))
        contract['stages'].append(contract['stages'][0])
        contract['stages'][0]['completion'][0]['verification'] = 'magic'
        errors = validate_method_contract(contract, 'BDD')
        self.assertTrue(any('duplicate stage id' in error for error in errors))
        self.assertTrue(any('invalid verification kind' in error for error in errors))

    def test_installed_method_bundle_is_checked(self):
        with tempfile.TemporaryDirectory() as directory:
            project = Path(directory)
            initialize(project, [], ai='generic')
            self.assertEqual(verify(project), [])
            method_file = project / '.agents/skills/dd/methods/tdd/method.json'
            method_file.write_text('{broken', encoding='utf-8')
            self.assertTrue(any('cannot read method.json' in error for error in verify(project)))


if __name__ == '__main__':
    unittest.main()
