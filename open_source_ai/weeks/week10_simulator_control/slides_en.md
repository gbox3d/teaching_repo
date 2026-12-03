---
marp: true
theme: default
paginate: true
header: "Open Source AI Applications · Week 10"
footer: "Python functions and Ollama tool calls"
---

<!-- _class: lead -->

# Period 1 · 20-minute explanation
## Direct Python control

---

## 0–3 min · Separate control functions

Manual commands and natural language use different forms.
The LED action and validation rules stay the same.

Both examples use the same rules for LED indices and brightness.
We begin with direct Python control.

---

## 3–6 min · Four functions and valid inputs

| Function | Input |
|---|---|
| `turn_on(index)` / `turn_off(index)` | Integer 0–3 |
| `set_brightness(index, value)` | Index 0–3, integer value 0–255 |
| `read_environment()` | No arguments |

Reject `True` and `False` for numeric arguments.

---

## 6–9 min · One project and a shared library

Prepare Python 3.12 and uv. The first installation needs internet access.
Unzip the [student lab](https://gbox3d.github.io/teaching_repo/open_source_ai/downloads/week10-simulator-lab.zip) and run `uv sync --locked` in `week10-simulator-lab/`.
In a full checkout, run it in Week 10's `examples/` directory.
Both install `wleno==0.1.0` from PyPI.

To install only the package in a new project: `uv add wleno`.
Examples import the API with `from wleno.control import Board`.

Scripts connect each `main()` to an `ex01`–`ex03` command.

---

## 9–12 min · Simulator and two connections

In terminal A, inside the installed project:

```powershell
uv run wleno --bind 127.0.0.1
```

TCP 8266 sends commands. HTTP 8080 serves `GET /state`.
Add `--no-window` for checks without a window.
Open terminal B in the same folder. ex01 needs no Ollama.

---

## 12–15 min · Persistent connection and events

A `hello` event arrives after connection.
Skip event lines while waiting for command replies.

Keep the same TCP connection during control.
New connections and disconnections preserve LED states.

Read the state before ending the program.

---

## 15–18 min · Manual command and observed state

Run `uv run ex01` and follow its manual command syntax.

Turn on LED 0, set LED 1 to 128, turn off LED 0, read sensors.
Refresh `http://127.0.0.1:8080/state` after each command.

Record arguments, command replies, and observed state.

---

## 18–20 min · Period 1 lab

Follow the manual control tasks in the [lab](lab.md).

Compare boundary values and invalid inputs.
Check empty input, another command, and exit.
Record why functions are shared and the state before exit.

Lab: 30 minutes. Break: 10 minutes.

---

<!-- _class: lead -->

# Period 2 · 20-minute explanation
## Ollama tool calling

---

## 0–3 min · Natural language and call proposals

Copy `.env.sample` to `.env` in `src/ex02_tools/`.
Check `WLENO_HTTP_PORT=8081`. The user asks “Turn on LED 0.”

The model proposes `turn_on` with `index=0` and `port=8081`.
Python validates the arguments and executes an allowed function.
Then it reads the actual state.

A proposal alone does not change the device.

---

## 3–6 min · Tool names and arguments

Read the body that `ask_ollama()` sends in `src/shared/__init__.py`.

| `POST /api/chat` field | What the model receives |
|---|---|
| `messages` | Control rules and port in `system`, LED or sensor request in `user` |
| `tools` | Names, descriptions, and schemas for four functions |

`turn_on` takes an LED `index` from 0 to 3 and a WlEno HTTP `port`.
The system message and `port` enum both use the port from `.env`.

---

## 6–9 min · Read Ollama’s tool calls

Start WlEno with `--http 8081`. Run `uv run ex02` and enter “Turn on LED 0.”

```json
{"name":"turn_on","arguments":{"index":0,"port":8081}}
```

Compare the expected proposal above with `function` in the printed `tool_calls`.
Start the runner with `uv run ex02 --serve` for the [REST Client exercise](examples/period2/README.md).

---

## 9–12 min · Validation before execution

`execute_tools()` checks every call’s name, arguments, and port against the startup configuration.

After validation, it sends `POST /leds` to `127.0.0.1:8081`.
The body `{"indices":[0],"brightness":255}` turns on LED 0.
One REST Client chat request returns the proposal and the resulting brightness in `state.leds`.

---

## 12–15 min · Rejected requests and state checks

`Turn on LED 4.`
`Set the temperature to 30 degrees.`

Request an invalid index and an unavailable operation.
Separate the proposal, validation, and actual state.

A blocked bad proposal remains a model error.

---

## 15–18 min · Repeated input and conversation state

Accept another request after each response. Skip empty lines.
Repeated input and retained conversation are different.

Distinguish “Turn it off” from “Turn off LED 0.”
Evaluation items do not rely on earlier conversation.

Each request uses the port from the same startup configuration.

---

## 18–20 min · Period 2 lab

In `uv run ex02`, enter “Turn on LED 0.” and then “Turn off LED 0.”

Check that brightness changes from 255 to 0. Compare out-of-range and unsupported requests.
Record actual responses to Korean and English inputs.
Separate success text from state agreement.

Lab: 30 minutes. Break: 10 minutes.

---

<!-- _class: lead -->

# Period 3 · 20-minute explanation
## Repeated checks on the same inputs

---

## 0–3 min · A fixed set of 16 cases

Open `control_cases.json` at the path printed by `uv run ex03`.
The loop in `main()` sends each of the 16 cases to `run_case(board, case)`.

```json
{
  "query": "0번 LED를 켜 주세요",
  "calls": [{"name": "turn_on", "arguments": {"index": 0}}]
}
```

Restart WlEno on its default ports. Evaluation uses the shared tools without `port`.
Only `query` goes to the model. Use `calls` to score its proposal.

---

## 3–6 min · Initial state and warm-up

After one warm-up, restore LEDs to `[0, 64, 128, 255]` before each case.

| Fields for the first case | Expected in a successful run |
|---|---|
| Expected call / model proposal | `turn_on(index=0)` for both |
| Expected / observed LEDs | `[255, 64, 128, 255]` for both |

Sensor cases also compare expected and observed temperature and humidity.

---

## 6–10 min · Selection, exact match, and control

Suppose the model proposes `set_brightness(index=0, value=255)` in case 1.
LED 0 reaches the expected brightness of 255.

- **Function selection** fails. The expected function is `turn_on`.
- **Exact match** fails. Names, arguments and call order must all match.
- **Control success** fails. It requires an exact match and matching state.

---

## 10–14 min · Median and p95 inference time

Measure only model inference.
Exclude LED restoration, execution, and HTTP state reads.

`summarize()` in `report.py` aggregates the inference times for the cases.
The median is the middle value and p95 is the 95th percentile. Exclude the warm-up.

---

## 14–17 min · Run evaluation and reproduce failures

The six no-call cases expect `[]`. A proposed call counts as a false call
even if Python blocks its execution.

Read the proposal and the reason for any error in the `ex03` output.
Set `.env` to the current port (8080), then try the same request in `uv run ex02`.
Cases with errors still count toward the total of 16.

---

## 17–20 min · Period 3 lab

Run the same 16 cases twice.
Record accuracy metrics and inference median/p95 separately.

Enter the same request in `ex02` and compare the function and arguments in both proposals.
If all pass, explain one case's call and state evidence.

Lab: 30 minutes. Break: 10 minutes.
