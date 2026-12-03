import http.client
import json
import re
import unittest
from http.server import HTTPServer
from pathlib import Path
from tempfile import TemporaryDirectory
from threading import Thread
from unittest.mock import patch

from ex02_tools.server import ChatHandler
from shared import OLLAMA_URL


class RestClientTests(unittest.TestCase):
    def setUp(self):
        self.port = 29123
        self.env_file = Path(self.enterContext(TemporaryDirectory())) / ".env"
        self.env_file.write_text(f"WLENO_HTTP_PORT={self.port}\n", encoding="utf-8")
        self.enterContext(patch("ex02_tools.ENV_FILE", self.env_file))
        self.model = self.enterContext(patch("ex02_tools.server.http_json"))
        self.board = self.enterContext(patch("ex02_tools.wleno_http.http_json"))

        request_file = Path(__file__).resolve().parents[1] / "src" / "ex02_tools" / "ollama.http"
        source = request_file.read_text(encoding="utf-8")
        self.assertIn("@wlenoPort = {{$dotenv WLENO_HTTP_PORT}}", source)
        self.assertEqual(re.findall(r"^POST (.+)$", source, re.MULTILINE), ["{{runnerUrl}}/api/chat"])
        block = next(part for part in source.split("\n### ") if "POST {{runnerUrl}}/api/chat" in part)
        model = re.search(r"^@model = (.+)$", source, re.MULTILINE).group(1)
        body = block.split("POST {{runnerUrl}}/api/chat", 1)[1].split("\n\n", 1)[1]
        self.request = json.loads(body.replace("{{model}}", model).replace("{{wlenoPort}}", str(self.port)))

        self.server = self.enterContext(HTTPServer(("127.0.0.1", 0), ChatHandler))
        thread = Thread(target=self.server.serve_forever, kwargs={"poll_interval": 0.01})
        thread.start()
        self.addCleanup(thread.join)
        self.addCleanup(self.server.shutdown)

    def send_request(self):
        connection = http.client.HTTPConnection(*self.server.server_address, timeout=3)
        try:
            connection.request("POST", "/api/chat", json.dumps(self.request), {"Content-Type": "application/json"})
            response = connection.getresponse()
            return response.status, json.loads(response.read())
        finally:
            connection.close()

    def test_one_request_executes_each_new_proposal_and_returns_state(self):
        self.assertIn(str(self.port), self.request["messages"][0]["content"])
        schemas = {item["function"]["name"]: item["function"]["parameters"] for item in self.request["tools"]}
        self.assertEqual(set(schemas), {"turn_on", "turn_off"})
        for schema in schemas.values():
            self.assertIn("port", schema["required"])
            self.assertEqual(schema["properties"]["port"]["enum"], [self.port])

        expected_writes = []
        for word, name, brightness in [("켜", "turn_on", 255), ("꺼", "turn_off", 0), ("켜", "turn_on", 255)]:
            with self.subTest(name=name):
                self.request["messages"][-1]["content"] = f"2번 LED를 {word} 줘."
                calls = [{"function": {"name": name, "arguments": {"index": 2, "port": self.port}}}]
                self.model.return_value = {"message": {"tool_calls": calls}}
                state = {"leds": [0, 0, brightness, 0]}
                self.board.side_effect = [{"app": "WlEno"}, {"result": "ok"}, state]
                status, body = self.send_request()
                self.assertEqual(status, 200, body)
                self.assertEqual(self.model.call_args.args, (OLLAMA_URL, self.request))
                self.assertEqual(body["tool_calls"], calls)
                self.assertEqual(body["results"], [{"result": "ok"}])
                self.assertEqual(body["state"], state)
                target = f"http://127.0.0.1:{self.port}"
                self.assertEqual(self.board.call_args.args, (target + "/state",))
                expected_writes.append((target + "/leds", {"indices": [2], "brightness": brightness}))
        writes = [call.args for call in self.board.call_args_list if len(call.args) == 2]
        self.assertEqual(writes, expected_writes)
        self.assertEqual(self.model.call_count, 3)

    def test_invalid_model_response_cannot_change_a_led(self):
        for proposal in [
            {"name": "turn_on", "arguments": {"index": 2, "port": self.port + 1}},
            {"name": "set_brightness", "arguments": {"index": 2, "value": 73, "port": self.port}},
            {},
        ]:
            with self.subTest(proposal=proposal):
                self.model.return_value = {"message": {"tool_calls": [{"function": proposal}]}}
                status, body = self.send_request()
                self.assertGreaterEqual(status, 400)
                self.assertTrue(body["error"])
                self.board.assert_not_called()

    def test_invalid_configuration_cannot_change_a_led(self):
        self.env_file.write_text("WLENO_HTTP_PORT=65536\n", encoding="utf-8")
        status, body = self.send_request()
        self.assertGreaterEqual(status, 400)
        self.assertTrue(body["error"])
        self.model.assert_not_called()
        self.board.assert_not_called()
