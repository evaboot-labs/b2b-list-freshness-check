"""python3 -m unittest test_freshness"""
import unittest

import freshness

OLD = {"Current Job": "VP Sales", "Company Name": "Acme", "Email": "a@acme.com", "Email Status": "safe"}


def action(verified=None, **new):
    return freshness.compare({"1": OLD}, {"1": {**OLD, **new}}, verified)[0]["action"]


class EmailAction(unittest.TestCase):
    def test_no_safe_new_email_means_check(self):
        self.assertEqual(action(**{"Email": "", "Email Status": ""}), "check the email")
        self.assertEqual(action(**{"Email": "b@acme.com", "Email Status": "riskier"}), "check the email")
        self.assertEqual(action(**{"Email Status": "invalid"}), "check the email")
        self.assertEqual(action({"a@acme.com": "invalid"}, **{"Email": "", "Email Status": ""}), "check the email")
        self.assertEqual(action(**{"Current Job": "CRO", "Email": "", "Email Status": ""}), "update the title, check the email")

    def test_a_safe_new_email_means_update(self):
        self.assertEqual(action(**{"Email": "b@acme.com"}), "update the email")
        self.assertEqual(action(**{"Current Job": "CRO", "Email": "b@acme.com"}), "update the title and the email")

    def test_a_good_email_is_left_alone(self):
        self.assertEqual(action(), "keep")
        self.assertEqual(action(**{"Current Job": "CRO"}), "update the title")
        self.assertEqual(action({"a@acme.com": "safe"}, **{"Email": "", "Email Status": ""}), "keep")


if __name__ == "__main__":
    unittest.main()
