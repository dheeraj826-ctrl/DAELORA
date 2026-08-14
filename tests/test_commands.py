import unittest

from commands import handle_command


class TestCommands(unittest.TestCase):

    def test_help_command(self):
        response, should_quit = handle_command("help")

        self.assertIn("Available commands", response)
        self.assertFalse(should_quit)

    def test_date_command(self):
        response, should_quit = handle_command("date")

        self.assertIn("It's ", response)
        self.assertFalse(should_quit)

    def test_time_command(self):
        response, should_quit = handle_command("time")

        self.assertIn("Now it's ", response)
        self.assertFalse(should_quit)

    def test_quit_command(self):
        response, should_quit = handle_command("q")

        self.assertEqual(response, "Goodbye")
        self.assertTrue(should_quit)

    def test_unknown_command(self):
        response, should_quit = handle_command("hello")

        self.assertIsNone(response)
        self.assertFalse(should_quit)

    def test_command_is_case_insensitive(self):
        response, should_quit = handle_command("HeLp")

        self.assertIn("Available commands", response)
        self.assertFalse(should_quit)

if __name__ == "__main__":
    unittest.main()