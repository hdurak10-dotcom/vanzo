import unittest

from agent import MiniAgent, SafeCalculator


class SafeCalculatorTests(unittest.TestCase):
    def setUp(self) -> None:
        self.calc = SafeCalculator()

    def test_addition(self):
        self.assertEqual(self.calc.evaluate("2+3"), 5)

    def test_order_of_operations(self):
        self.assertEqual(self.calc.evaluate("2*(3+4)"), 14)

    def test_rejects_non_numeric(self):
        with self.assertRaises(ValueError):
            self.calc.evaluate("'x'")


class MiniAgentTests(unittest.TestCase):
    def setUp(self) -> None:
        self.agent = MiniAgent()

    def test_help_command(self):
        response = self.agent.handle("help")
        self.assertIn("Available commands", response.message)
        self.assertFalse(response.should_exit)

    def test_echo_command(self):
        response = self.agent.handle("echo hello world")
        self.assertEqual(response.message, "hello world")

    def test_calc_command(self):
        response = self.agent.handle("calc 3+7")
        self.assertEqual(response.message, "Result: 10")

    def test_unknown_command(self):
        response = self.agent.handle("foobar")
        self.assertIn("Unknown command", response.message)

    def test_exit_command(self):
        response = self.agent.handle("exit")
        self.assertTrue(response.should_exit)


if __name__ == "__main__":
    unittest.main()
