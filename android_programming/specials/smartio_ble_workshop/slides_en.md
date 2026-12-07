---
marp: true
theme: default
paginate: true
header: Mobile Programming · SmartIO Workshop
---

# SmartIO Workshop
## Reading Contacts and BLE I/O

Find and connect to a device. Send LED commands and check sensor responses in the app.

90 minutes · Android Studio · Fake mode without a physical BLE board

---

# 90-minute Schedule

| Time | Topic |
|---|---|
| 0–15 min | Device list, saved device information, and contacts |
| 15–35 min | BLE scanning, connection, and the control screen |
| 35–55 min | Turning an LED on and off and reading responses |
| 55–70 min | Input history and reconnection |
| 70–90 min | Hands-on practice in Fake mode |

---

# Open the Single SmartIO Example

- Open the workshop's `examples/` folder in Android Studio and run `app`.
- The app starts in Fake mode. Tap Scan to find virtual devices.
- Add two sample names for the contacts demonstration.

[How to run the example (Korean)](examples/README.md)

---

# 0–15 min · The Device List and App Settings

- An `ArrayAdapter` displays device names in the `ListView`.
- After adding scan results, call `notifyDataSetChanged()` to refresh the list.
- A tap uses the address stored at the same list position.
- Reconnect reuses the last address saved in `SharedPreferences`.

---

# 0–15 min · Reading Contact Names

- The Show Contacts button initiates the `READ_CONTACTS` permission request.
- With permission, `ContentResolver` queries `ContactsContract`.
- The example reads display names and lists them in name order.

In `ContactsReader.kt`, check the column and sort order used in the query.

---

# 15–35 min · Scan and Choose a Device

1. Tap Scan and watch the Fake devices appear.
2. Tap `ESP32_BLE_FAKE1`.
3. Watch the state change from **Connecting** to **Discovering** to **Ready**.
4. Open the control screen to reuse the connection.

---

# 15–35 min · The Connection State Controls the UI

- `connectionState` is a `StateFlow` containing the current connection state.
- `repeatOnLifecycle(STARTED)` runs `collect` while the screen is started.
- The collector updates the state label and buttons. The control screen button becomes available at `READY`.

---

# 15–35 min · What GATT Does with a BLE Device

- Connect using the address from the scan result.
- Find the GATT service and characteristic for commands and responses.
- Write commands to the characteristic and receive responses via subscribed notifications.
- In Fake mode, `FakeBleunoClient` produces the state changes and responses.

`MainActivity.kt` handles device selection and updates the connection state on screen.

---

# 35–55 min · Turn the LED On and Off

| Action | Command sent | Response message |
|---|---|---|
| Enter LED `0` and turn the switch on | `on 0` | `led(s) on` |
| Enter LED `0` and turn the switch off | `off 0` | `led(s) off` |

Match each command with its response containing `"result":"ok"` in the log.

---

# 35–55 min · Check the LED Index Before Sending

- LED indexes are `0–3`. Use `-1` for all LEDs.
- `isAllowedIndex()` checks the index.
- Send while ready. After sending, the app briefly disables buttons to prevent repeated input.

`ControlActivity.kt` builds the LED commands.

---

# 35–55 min · Read the Result in the JSON Response

```json
{"result":"ok","ms":"led(s) on"}
```

- Inspect the line received by `onMessage`.
- A `result` of `ok` means success.
- For `err` or `fail`, inspect the log and the error dialog for the `ms` message.

---

# 55–70 min · Sensor Responses and Input Events

| Incoming data | How to identify it | History entry |
|---|---|---|
| Sensor response | A `value` received after sending `dht11` | E.g. `[24.5,40.0]` |
| Fake input event | `event` equals `input` | E.g. input = 1 |

Check `event` first in `onMessage`. Input events also contain `value`.

---

# 55–70 min · Reconnect to the Same Device

1. Go back from the control screen.
2. Tap the connection loss test button and check that the state shows Lost.
3. Tap Reconnect. The app uses the last saved address.
4. When Ready returns, open the control screen again.

---

# 70–90 min · 20-minute Hands-on Practice

| Time | Action |
|---|---|
| 5 min | Scan, connect to a Fake device, and open the control screen |
| 5 min | Turn LED 0 on and off and check the success responses |
| 5 min | Collect two sensor readings or more, then tap Stop |
| 5 min | Go back, simulate a lost connection, and reconnect |

[Practice steps and observations (Korean)](README.md#20분-종합-실습)

---

# 70–90 min · Check Your Results

- Record one LED command and its success response from the log.
- Explain which JSON field distinguishes a sensor response from a Fake input event.
- Compare the state label after simulating a lost connection and after reconnecting.

---

# Follow the Code in the Finished Example

1. In `MainActivity.kt`, find the handlers for Scan and Show Contacts.
2. In `ControlActivity.kt`, find where the app sends an LED command and handles each response type.
3. In `FakeBleunoClient.kt`, find the simulated JSON the app receives.

[Example source guide (Korean)](examples/README.md)
