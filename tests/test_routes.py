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
