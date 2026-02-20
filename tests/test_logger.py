import sys
import os
import unittest
import tempfile
from pathlib import Path
from unittest.mock import MagicMock

sys.path.insert(0, str(Path(__file__).parent.parent))
from conversation import Logger, CYAN


def make_agent(name="Jeeves", model="llama3.2"):
    agent = MagicMock()
    agent.name = name
    agent.model = model
    return agent


class TestLoggerFrontmatter(unittest.TestCase):
    def test_creates_md_file_with_frontmatter(self):
        with tempfile.TemporaryDirectory() as tmp:
            agent1 = make_agent("Jeeves", "llama3.2")
            agent2 = make_agent("Wooster", "llama3.2")
            logger = Logger(agent1, agent2, log_dir=tmp)
            logger.close()

            files = list(Path(tmp).glob("conversation_*.md"))
            self.assertEqual(len(files), 1)

            content = files[0].read_text(encoding="utf-8")
            self.assertTrue(content.startswith("---"))
            self.assertIn("date:", content)
            self.assertIn("agent1:", content)
            self.assertIn("agent2:", content)


class TestLoggerMessageOutput(unittest.TestCase):
    def test_log_message_writes_markdown_without_ansi(self):
        with tempfile.TemporaryDirectory() as tmp:
            agent1 = make_agent("Jeeves", "llama3.2")
            agent2 = make_agent("Wooster", "llama3.2")
            logger = Logger(agent1, agent2, log_dir=tmp)
            logger.log_message(agent1, CYAN, "hello there")
            logger.close()

            content = list(Path(tmp).glob("conversation_*.md"))[0].read_text(encoding="utf-8")
            self.assertIn("### Jeeves \u2014", content)
            self.assertIn("hello there", content)
            self.assertNotIn("\033[", content)


class TestLoggerGracefulDegradation(unittest.TestCase):
    def test_unwritable_dir_does_not_raise(self):
        with tempfile.TemporaryDirectory() as tmp:
            bad_path = os.path.join(tmp, "no_access")
            os.makedirs(bad_path)
            os.chmod(bad_path, 0o000)
            try:
                agent1 = make_agent()
                agent2 = make_agent("Wooster")
                logger = Logger(agent1, agent2, log_dir=bad_path)
                self.assertIsNone(logger._file)
            finally:
                os.chmod(bad_path, 0o700)


if __name__ == "__main__":
    unittest.main()
