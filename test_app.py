"""Streamlit smoke tests. No requests leave the process."""

import os
import unittest
from unittest.mock import patch
from streamlit.testing.v1 import AppTest


class AppTests(unittest.TestCase):
    def test_empty_passage(self):
        with patch("openai.OpenAI") as client:
            app = AppTest.from_file("main.py", default_timeout=30).run()
            app.button[0].click().run()
            self.assertFalse(app.exception)
            self.assertTrue(app.warning)
            client.assert_not_called()

    def test_missing_key(self):
        with (
            patch.dict(os.environ, {"OPENAI_API_KEY": ""}),
            patch("openai.OpenAI") as client,
        ):
            app = AppTest.from_file("main.py", default_timeout=30)
            app.secrets["OPENAI_API_KEY"] = ""
            app.run()
            app.text_area[0].set_value("Sample 3 MPa")
            app.button[0].click().run()
            self.assertFalse(app.exception)
            self.assertTrue(app.warning)
            client.assert_not_called()

    def test_sample(self):
        with (
            patch.dict(os.environ, {"OPENAI_API_KEY": "mock-only"}),
            patch("openai.OpenAI") as client,
        ):
            send = client.return_value.chat.completions.create
            send.return_value.choices[0].message.content = "Edited 3 MPa"
            app = AppTest.from_file("main.py", default_timeout=30).run()
            app.text_area[0].set_value("Sample 3 MPa")
            app.button[0].click().run()
            self.assertFalse(app.exception)
            self.assertEqual(app.text[0].value, "Edited 3 MPa")
            self.assertEqual(
                send.call_args.kwargs["messages"][-1]["content"], "Sample 3 MPa"
            )
            self.assertEqual(send.call_count, 1)
