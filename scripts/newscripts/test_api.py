"""Tests for the API and rules. Run with:  python -m unittest test_api -v
Uses Flask's built-in test client, so the server doesn't need to be running.
"""

import unittest

from app import app

S = "test-session"


class ApiTests(unittest.TestCase):
    def setUp(self):
        self.client = app.test_client()

    def check(self, session, check_id="author"):
        return self.client.post("/api/check", json={
            "session_id": session, "scenario_id": "fake-article", "check_id": check_id})

    def answer(self, session, choice_id):
        return self.client.post("/api/answer", json={
            "session_id": session, "scenario_id": "fake-article", "choice_id": choice_id})

    def test_list_scenarios(self):
        r = self.client.get("/api/scenarios")
        self.assertEqual(r.status_code, 200)
        self.assertEqual(r.get_json()[0]["id"], "fake-article")

    def test_scenario_hides_answers(self):
        data = self.client.get("/api/scenarios/fake-article").get_json()
        self.assertNotIn("safe", data["choices"][0])
        self.assertNotIn("clue", data["checks"][0])

    def test_unknown_scenario_is_404(self):
        self.assertEqual(self.client.get("/api/scenarios/nope").status_code, 404)

    def test_check_returns_clue(self):
        r = self.check(S + "-clue")
        self.assertEqual(r.status_code, 200)
        self.assertIn("author", r.get_json()["clue"])

    def test_safe_choice_without_checking_does_not_complete(self):
        data = self.answer(S + "-nocheck", "dont-share-tell").get_json()
        self.assertTrue(data["safe"])
        self.assertFalse(data["complete"])

    def test_safe_choice_after_checking_completes(self):
        self.check(S + "-checked")
        data = self.answer(S + "-checked", "dont-share-tell").get_json()
        self.assertTrue(data["complete"])

    def test_unsafe_choice_gives_feedback(self):
        data = self.answer(S + "-unsafe", "share").get_json()
        self.assertFalse(data["safe"])
        self.assertTrue(data["feedback"])

    def test_bad_choice_id_is_400(self):
        self.assertEqual(self.answer(S, "made-up").status_code, 400)

    def test_missing_fields_is_400(self):
        r = self.client.post("/api/answer", json={"session_id": S})
        self.assertEqual(r.status_code, 400)


if __name__ == "__main__":
    unittest.main()
