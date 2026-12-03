"""2교시 도구의 port 인자와 WlEno HTTP 요청."""

from copy import deepcopy

from wleno.control import http_json, validate_calls

from shared import TOOLS


def tools_for_port(port):
    tools = deepcopy(TOOLS)
    for tool in tools:
        parameters = tool["parameters"]
        parameters["properties"]["port"] = {
            "type": "integer", "enum": [port], "description": "Local WlEno HTTP port."
        }
        parameters["required"].append("port")
    return tools


def read_state(port):
    return http_json(f"http://127.0.0.1:{port}/state", timeout=5)


def execute_tools(calls, port):
    # 요청 전체를 검사한 다음에만 시뮬레이터에 접속한다.
    commands = []
    for call in calls:
        args = call["arguments"]
        if not isinstance(args, dict) or type(args.get("port")) is not int or args["port"] != port:
            raise ValueError(f"호출 인자 port는 설정한 포트({port})와 같은 정수여야 합니다.")
        tool_args = args.copy()
        del tool_args["port"]
        commands.append({"name": call["name"], "arguments": tool_args})
    validate_calls(commands)
    if not commands:
        return []

    base_url = f"http://127.0.0.1:{port}"
    if http_json(base_url + "/info", timeout=5).get("app") != "WlEno":
        raise ValueError(f"HTTP {port}에서 WlEno를 확인할 수 없습니다.")
    replies = []
    for command in commands:
        name, args = command["name"], command["arguments"]
        if name == "read_environment":
            state = read_state(port)
            replies.append({"temperature": state["temperature"], "humidity": state["humidity"]})
        else:
            if name == "set_brightness":
                brightness = args["value"]
            else:
                brightness = {"turn_on": 255, "turn_off": 0}[name]
            body = {"indices": [args["index"]], "brightness": brightness}
            replies.append(http_json(base_url + "/leds", body, timeout=5))
    return replies
