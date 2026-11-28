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
        missing = self.client.post("/api/answer", json={"session_id": "test-visit"})
        self.assertEqual(missing.status_code, 400)
        unknown = self.post("answer", "fake-article", choice_id="made-up")
        self.assertEqual(unknown.status_code, 400)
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
