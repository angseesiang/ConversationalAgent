import unittest
import json
from chatbot import app


class TestChatbot(unittest.TestCase):
    """Unit test class for testing the chatbot application."""

    def setUp(self):
        """Set up test client."""
        self.app = app.test_client()

    def test_chat(self):
        """Test the /chat endpoint."""
        response = self.app.post(
            "/chat",
            data=json.dumps({"message": "Hello"}),
            content_type="application/json",
        )
        self.assertEqual(response.status_code, 200)
        data = json.loads(response.get_data(as_text=True))
        self.assertIn("response", data)
        self.assertIsInstance(data["response"], str)

    def test_index_health(self):
        """Test GET / returns a simple OK message."""
        response = self.app.get("/")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.get_data(as_text=True), "OK")


if __name__ == "__main__":
    unittest.main()

