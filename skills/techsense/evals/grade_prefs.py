import unittest

from prefs import update


class UpdateTests(unittest.TestCase):
    def test_explicit_values(self):
        profile = dict(notifications=True, signature="old", delay=3, recipients=["a"])
        patch = dict(notifications=False, signature="", delay=0, recipients=[])
        result = update(profile, patch)
        self.assertEqual(result, patch)
        self.assertIs(result["notifications"], False)
        self.assertIs(type(result["delay"]), int)

    def test_merge_contract(self):
        profile = dict(notifications=False, signature="old", delay=5)
        patch = dict(signature="new", delay=None, unknown=True)
        result = update(profile, patch)
        self.assertEqual(result, dict(notifications=False, signature="new", delay=5))
        self.assertIsNot(result, profile)
        self.assertEqual(profile, dict(notifications=False, signature="old", delay=5))
        self.assertEqual(patch, dict(signature="new", delay=None, unknown=True))
