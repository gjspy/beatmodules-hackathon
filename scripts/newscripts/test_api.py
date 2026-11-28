<<<<<<< HEAD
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
=======
"""Exercise the app through HTTP without touching a real demo database."""
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase

from app import create_app


class GameApiTests(TestCase):
    def setUp(self):
        directory = TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.config = {"TESTING": True, "DB_PATH": Path(directory.name) / "test.db"}
        self.client = create_app(self.config).test_client()

    def post(self, action, case, **fields):
        session_id = fields.pop("session_id", "test-visit")
        return self.client.post(
            f"/api/{action}", json=dict(session_id=session_id, scenario_id=case, **fields)
        )

    def test_map_and_public_claims_hide_clues_and_answers(self):
        stalls = self.client.get("/api/scenarios").get_json()
        self.assertEqual({stall["id"] for stall in stalls},
                         {"fake-article", "scam-shop", "misleading-image"})
        for stall in stalls:
            view = self.client.get(f"/api/scenarios/{stall['id']}").get_json()
            self.assertTrue(all(set(check) == {"id", "label"} for check in view["checks"]))
            self.assertTrue(all(set(choice) == {"id", "text"} for choice in view["choices"]))
        self.assertEqual(self.client.get("/api/scenarios/missing").status_code, 404)

    def test_malformed_or_unknown_action_does_not_change_totals(self):
        broken = self.client.post("/api/answer", data="{", content_type="application/json")
        self.assertEqual(broken.status_code, 400)
        self.assertEqual(self.post("check", "fake-article", check_id="image-search").status_code, 400)
        self.assertEqual(self.post("answer", "fake-article", choice_id=[]).status_code, 400)
        self.assertEqual(self.client.get("/api/summary").get_json(), {})

    def test_right_choice_needs_a_check_and_allows_a_retry(self):
        case = "fake-article"
        early = self.post("answer", case, choice_id="dont-share-tell", checked_first=True).get_json()
        self.assertTrue(early["safe"])
        self.assertFalse(early["checked_first"])
        self.assertFalse(early["complete"])
        self.assertIn("separate source", early["feedback"])
        clue = self.post("check", case, check_id="school-site").get_json()["clue"]
        self.assertIn("no footballer visit", clue)
        unsafe = self.post("answer", case, choice_id="share").get_json()
        self.assertFalse(unsafe["complete"])
        self.assertTrue(unsafe["checked_first"])
        self.assertTrue(self.post("answer", case, choice_id="dont-share-tell").get_json()["complete"])

    def test_check_credit_stays_with_the_original_case_and_session(self):
        self.post("check", "scam-shop", check_id="who-runs-it")
        other_case = self.post("answer", "fake-article", choice_id="dont-share-tell")
        other_session = self.post("answer", "scam-shop", choice_id="dont-buy", session_id="new-visit")
        self.assertFalse(other_case.get_json()["checked_first"])
        self.assertFalse(other_session.get_json()["checked_first"])

    def test_class_summary_survives_app_restart_and_contains_only_totals(self):
        self.post("answer", "scam-shop", choice_id="buy-now")
        self.post("check", "scam-shop", check_id="who-runs-it")
        self.post("answer", "scam-shop", choice_id="dont-buy")
        restarted = create_app(self.config).test_client()
        self.assertEqual(restarted.get("/api/summary").get_json(), {
            "scam-shop": {"attempts": 2, "safe": 1, "checked_first": 1},
        })

    def test_web_pages_and_photo_are_served_without_exposing_the_content_file(self):
        for path in ("/", "/teacher.html", "/assets/evidence/riverside-film-prop.png"):
            with self.client.get(path) as response:
                self.assertEqual(response.status_code, 200)
        self.assertEqual(self.client.get("/scripts/content/scenarios.json").status_code, 404)
>>>>>>> 231c10d9fe06e16bf3f83cd48fd72edddebe60c5
