"""Tests for the Account routes"""
from unittest import TestCase
from service import app, db
from service.models import Account

DATA = {"name": "John Doe", "email": "jdoe@example.com"}


class TestAccountRoutes(TestCase):
    """Account route tests"""

    def setUp(self):
        self.context = app.app_context()
        self.context.push()
        db.session.query(Account).delete()
        db.session.commit()
        self.client = app.test_client()

    def tearDown(self):
        db.session.remove()
        self.context.pop()

    def _create(self):
        response = self.client.post("/accounts", json=DATA)
        self.assertEqual(response.status_code, 201)
        return response.get_json()["id"]

    def test_create_and_list(self):
        """It should Create and List accounts"""
        self._create()
        response = self.client.get("/accounts")
        self.assertEqual(len(response.get_json()), 1)

    def test_bad_create(self):
        """It should reject bad requests"""
        self.assertEqual(self.client.post("/accounts", data="x").status_code, 415)
        self.assertEqual(self.client.post("/accounts", json={}).status_code, 400)

    def test_read_update_delete(self):
        """It should Read, Update and Delete an account"""
        url = f"/accounts/{self._create()}"
        self.assertEqual(self.client.get(url).status_code, 200)
        self.assertEqual(self.client.put(url, json=DATA).status_code, 200)
        self.assertEqual(self.client.put(url, json={}).status_code, 400)
        self.assertEqual(self.client.delete(url).status_code, 204)
        self.assertEqual(self.client.get(url).status_code, 404)
        self.assertEqual(self.client.put(url, json=DATA).status_code, 404)

    def test_security_headers(self):
        """It should return security headers"""
        headers = self.client.get("/accounts").headers
        self.assertEqual(headers.get("X-Frame-Options"), "SAMEORIGIN")
        self.assertEqual(headers.get("X-Content-Type-Options"), "nosniff")
        self.assertIn("Content-Security-Policy", headers)
        self.assertIn("Referrer-Policy", headers)

    def test_cors_policy(self):
        """It should return a CORS header"""
        headers = self.client.get("/accounts").headers
        self.assertIn("Access-Control-Allow-Origin", headers)

    def test_index(self):
        """It should return the home page"""
        self.assertEqual(self.client.get("/").status_code, 200)
