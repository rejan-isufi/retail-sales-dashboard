from pathlib import Path
import unittest
from streamlit.testing.v1 import AppTest

class SmokeTest(unittest.TestCase):
    def test_demo_dashboard(self):
        app = AppTest.from_file(str(Path(__file__).resolve().parents[1] / "app.py"), default_timeout=60).run()
        self.assertEqual(len(app.exception), 0)
        self.assertEqual(len(app.metric), 3)
        self.assertGreater(float(app.metric[0].value.replace(",", "")), 0)

if __name__ == "__main__":
    unittest.main()
