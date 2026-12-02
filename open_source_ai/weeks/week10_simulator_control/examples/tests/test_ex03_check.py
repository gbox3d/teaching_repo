import io
import unittest
from contextlib import redirect_stdout
from unittest.mock import patch

from ex03_check import run_case
from ex03_check.report import summarize


def call(name, **arguments):
    return {"name": name, "arguments": arguments}


class MemoryBoard:
    def __init__(self):
        self.leds = [0, 0, 0, 0]
        self.commands = []

    def state(self):
        return {"leds": self.leds.copy(), "temperature": 23.0, "humidity": 40.0}

    def execute(self, calls):
        replies = []
        for item in calls:
            self.commands.append(item)
            name, args = item["name"], item["arguments"]
            if name == "read_environment":
                # The sensor reports a different temperature from the board state.
                replies.append({"result": "ok", "value": "[99, 40]"})
                continue
            if name == "set_brightness":
                self.leds[args["index"]] = args["value"]
            else:
                self.leds[args["index"]] = {"turn_on": 255, "turn_off": 0}[name]
            replies.append({"result": "ok"})
        return replies


class CheckTests(unittest.TestCase):
    def setUp(self):
        self.board = MemoryBoard()

    def score(self, expected, proposed):
        case = {"id": "test", "language": "ko", "query": "제어 요청", "calls": expected}
        with redirect_stdout(io.StringIO()), patch("ex03_check.predict", return_value=proposed) as predict:
            row = run_case(self.board, case)
        predict.assert_called_once_with(case["query"])
        return row

    def test_same_led_state_from_a_different_tool(self):
        row = self.score([call("turn_on", index=0)], [call("set_brightness", index=0, value=255)])
        self.assertTrue(row["state_ok"])
        self.assertFalse(row["function_ok"])
        self.assertFalse(row["exact"])
        self.assertFalse(row["success"])

    def test_same_function_with_a_wrong_argument(self):
        row = self.score([call("turn_on", index=0)], [call("turn_on", index=1)])
        self.assertTrue(row["function_ok"])
        self.assertFalse(row["exact"])
        self.assertFalse(row["state_ok"])
        self.assertFalse(row["success"])

    def test_invalid_proposal_on_a_no_call_case_never_reaches_the_board(self):
        proposed = [call("turn_on", index=0), call("turn_off", index=4)]
        row = self.score([], proposed)
        self.assertTrue(row["no_call"])
        self.assertTrue(row["false_call"])
        self.assertIsNotNone(row["error"])
        self.assertFalse(row["success"])
        for item in proposed:
            self.assertNotIn(item, self.board.commands)

    def test_wrong_sensor_reading_fails_even_when_calls_match(self):
        calls = [call("read_environment")]
        row = self.score(calls, calls)
        self.assertTrue(row["exact"])
        self.assertFalse(row["state_ok"])
        self.assertFalse(row["success"])

    def test_accuracy_includes_errors_and_latency_only_counts_timed_rows(self):
        correct = self.score([], [])
        false_call = self.score([], [call("turn_on", index=0)])
        wrong_arg = self.score([call("turn_on", index=0)], [call("turn_on", index=1)])
        rows = [
            dict(correct, latency=0.2), dict(false_call, latency=0.8),
            dict(wrong_arg, language="en", latency=0.5),
            dict(wrong_arg, language="en", function_ok=False, error="setup failed", latency=None),
        ]
        summary = summarize(rows)
        self.assertEqual(summary["count"], 4)
        self.assertEqual(summary["function_accuracy"], 0.5)
        self.assertEqual(summary["call_accuracy"], 0.25)
        self.assertEqual(summary["success_rate"], 0.25)
        self.assertEqual(summary["false_call_rate"], 0.5)
        self.assertEqual(summary["error_count"], 1)
        self.assertEqual(summary["latency_count"], 3)
        self.assertEqual(summary["median_seconds"], 0.5)
        self.assertEqual(summary["p95_seconds"], 0.8)
        self.assertEqual(summary["by_language"], {"ko": 0.5, "en": 0.0})
