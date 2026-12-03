import io
import unittest
from contextlib import redirect_stderr, redirect_stdout
from copy import deepcopy
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

from ex02_tools import main
from ex02_tools.wleno_http import execute_tools
from shared import TOOLS


def tool(name, **arguments):
    return {"name": name, "arguments": arguments}


class ToolPortTests(unittest.TestCase):
    def use_temporary_env(self):
        env_file = Path(self.enterContext(TemporaryDirectory())) / ".env"
        self.enterContext(patch("ex02_tools.ENV_FILE", env_file))
        return env_file

    def test_configured_port_reaches_system_prompt_tool_schema_and_execution(self):
        question = "0번 LED를 켜 줘."
        original = deepcopy(TOOLS)
        env_file = self.use_temporary_env()
        for port in (8081, 9123):
            env_file.write_text(f"WLENO_HTTP_PORT={port}\n", encoding="utf-8")
            proposed = tool("turn_on", port=port, index=0)
            response = {"message": {"tool_calls": [{"function": proposed}]}}
            with (
                self.subTest(port=port),
                patch("builtins.input", side_effect=[question, "/bye"]),
                patch("shared.http_json", return_value=response) as ollama,
                patch("ex02_tools.execute_tools") as execute,
                patch("ex02_tools.read_state", return_value={"leds": [255, 0, 0, 0]}) as read,
                redirect_stdout(io.StringIO()),
            ):
                main([])
            request = ollama.call_args.args[1]
            system, user = request["messages"]
            self.assertEqual(system["role"], "system")
            self.assertIn(str(port), system["content"])
            self.assertEqual(user, {"role": "user", "content": question})
            schemas = [item["function"] for item in request["tools"]]
            self.assertEqual([s["name"] for s in schemas], [s["name"] for s in original])
            for schema in schemas:
                parameters = schema["parameters"]
                self.assertIn("port", parameters["required"])
                self.assertEqual(parameters["properties"]["port"]["enum"], [port])
            execute.assert_called_once_with([proposed], port)
            read.assert_called_once_with(port)
        self.assertEqual(TOOLS, original)

    def test_missing_or_invalid_env_is_rejected_before_prompting(self):
        env_file = self.use_temporary_env()
        for value in [None, "", "0", "65536", "7.5"]:
            if value is not None:
                env_file.write_text(f"WLENO_HTTP_PORT={value}\n", encoding="utf-8")
            with (
                self.subTest(value=value), patch("builtins.input", side_effect=EOFError) as prompt,
                redirect_stderr(io.StringIO()), self.assertRaises(SystemExit) as error,
            ):
                main([])
            self.assertTrue(error.exception.code)
            prompt.assert_not_called()

    @patch("ex02_tools.wleno_http.http_json")
    def test_all_four_tools_use_the_selected_http_service(self, http):
        port = 9123
        base = f"http://127.0.0.1:{port}"
        state = {"temperature": 24.5, "humidity": 40.0, "leds": [255, 0, 128, 0]}
        http.side_effect = [{"app": "WlEno"}, {"result": "ok"}, {"result": "ok"},
                            {"result": "ok"}, state]
        replies = execute_tools([
            tool("turn_on", port=port, index=0), tool("turn_off", port=port, index=1),
            tool("set_brightness", port=port, index=2, value=128), tool("read_environment", port=port),
        ], port)
        self.assertEqual([entry.args for entry in http.call_args_list], [
            (base + "/info",),
            (base + "/leds", {"indices": [0], "brightness": 255}),
            (base + "/leds", {"indices": [1], "brightness": 0}),
            (base + "/leds", {"indices": [2], "brightness": 128}),
            (base + "/state",),
        ])
        self.assertEqual(replies[-1], {"temperature": 24.5, "humidity": 40.0})

    @patch("ex02_tools.wleno_http.http_json")
    def test_invalid_second_call_prevents_first_led_write(self, http):
        first = tool("turn_on", port=8081, index=0)
        for arguments in [dict(index=1), dict(index=1, port=9123),
                          dict(index=1, port="8081"), dict(index=4, port=8081)]:
            with self.subTest(arguments=arguments), self.assertRaises(ValueError):
                execute_tools([first, tool("turn_off", **arguments)], 8081)
        http.assert_not_called()

    @patch("ex02_tools.wleno_http.http_json", return_value={"app": "other"})
    def test_unrelated_service_never_receives_a_write(self, http):
        with self.assertRaises(ValueError):
            execute_tools([tool("turn_on", port=8081, index=0)], 8081)
        self.assertEqual([entry.args for entry in http.call_args_list], [("http://127.0.0.1:8081/info",)])
