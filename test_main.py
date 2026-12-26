import json
import subprocess
import sys
import unittest
from pathlib import Path
from main import transform


class Tests(unittest.TestCase):
    def test_example(self):
        self.assertEqual(transform('1\n00:00:00,000 --> 00:00:02,000\nHello\n\n2\n00:00:01,500 --> 00:00:03,000\nWorld'), [[1, 2, 500]])

    def test_boundary(self):
        self.assertEqual(transform('1\n00:00:00,000 --> 00:00:01,000\na\n\n2\n00:00:01,000 --> 00:00:02,000\nb'), [])

    def test_pipe(self):
        run = subprocess.run([sys.executable, "main.py"], input='1\n00:00:00,000 --> 00:00:02,000\nHello\n\n2\n00:00:01,500 --> 00:00:03,000\nWorld',
                             text=True, capture_output=True, check=True)
        self.assertEqual(json.loads(run.stdout), [[1, 2, 500]])

    def test_file(self):
        output = subprocess.check_output([sys.executable, "main.py", "example.txt"])
        self.assertEqual(json.loads(output), [[1, 2, 500]])


if __name__ == "__main__":
    unittest.main()
