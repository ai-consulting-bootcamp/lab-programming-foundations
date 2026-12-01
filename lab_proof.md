# Lab Proof – M1.01 Programming Foundation Exercises

**Author:** Mariana Malpartida
**Lab:** HomeGuard Smart Home Security System Simulator (Ironhack – AI Consulting & Integrations)

---

## 1. Lab goal and artifact

**Goal:** build a simulator that reads home sensors (motion, door, temperature, smoke), detects abnormal conditions, and triggers security, safety and comfort alerts depending on the house mode (HOME, AWAY, SLEEP).

**Artifact:** [`homeguard_system.ipynb`](homeguard_system.ipynb). Run it top to bottom with **Run All** (Python 3.11, no extra packages).

| Step | What I built | Where |
|---|---|---|
| 1. Setup | Imports, modes, severities, and all temperature thresholds in one place | Cell "Step 1" |
| 2. Data structures | `create_sensor()` and `create_alert()` return dictionaries. 4 sensors for the Peterson home | Cell "Step 2" |
| 3. If/else logic | `is_abnormal_reading()` and `should_trigger_security_alert()` answer yes/no questions | Cell "Step 3" |
| 4. Functions | `generate_reading()`, `process_reading()`, `trigger_alert()`, `log_event()` | Cell "Step 4" |
| 5. Class | `Sensor` class with `read()`, `isAbnormal()`, `reset()`, `__str__()` and a `to_dict()` helper | Cell "Step 5" |
| 6. Integration | `run_simulation()`: simulated clock, formatted output, break-in detection, alert summary | Cell "Step 6" |
| 7. Testing | Security, safety and comfort tests, plus SLEEP mode | Cells "Step 7" |

### Design decisions (where I went beyond the templates)

- **Severity by type:** safety = `CRITICAL`, security = `HIGH`, comfort = `LOW`. `HIGH` and `CRITICAL` alerts also log "Sending notification to homeowner...".
- **SLEEP mode rule:** a door opening at night is a security alert, but motion is not (people walk around at night).
- **Possible break-in:** if 2 or more security alerts happen in the same minute, the system raises an extra `CRITICAL` alert. This covers the requirement "multiple sensors triggered simultaneously".
- **Realistic readings:** dangerous events are rare. Smoke is detected 5% of the time, an open door 25%, motion 30%. Temperature is normal (62–78°F) 80% of the time.
- **Reuse instead of rewrite:** the `Sensor` class reuses the Step 3–4 functions through `to_dict()`, so the decision rules exist in one place only.
- **Simulated clock:** each loop moves the clock forward 1 minute (like the sample output), instead of printing the real time.
- **Repeatable tests:** `run_simulation()` accepts a `seed`, so a random run can be reproduced exactly.

---

## 2. Input / run

I ran the same simulation 3 times with the **same random readings** (`seed=3`), changing only the mode. This isolates the effect of the mode on the decisions.

```python
run_simulation(duration_minutes=4, system_mode="AWAY",  seed=3, delay=0)
run_simulation(duration_minutes=4, system_mode="HOME",  seed=3, delay=0)
run_simulation(duration_minutes=4, system_mode="SLEEP", seed=3, delay=0)
```

The house produced the same readings in all 3 runs:

| Minute | Motion | Front Door | Kitchen | Smoke |
|---|---|---|---|---|
| 1 | DETECTED | CLOSED | 77°F | CLEAR |
| 2 | DETECTED | OPEN | 63°F | CLEAR |
| 3 | DETECTED | CLOSED | 77°F | CLEAR |
| 4 | No activity | OPEN | 78°F | CLEAR |

---

## 3. Evidence produced

| Mode | Alerts | Why |
|---|---|---|
| AWAY | 5 HIGH + 1 CRITICAL | Every motion and open door is suspicious. In minute 2, motion and door at once trigger **possible break-in** |
| HOME | 4 LOW | Motion and open door are normal at home. The kitchen is outside 65–75°F every minute, so comfort notices |
| SLEEP | 2 HIGH | Motion is ignored at night, but the front door opening is not |

**Safety test** (fixed values, `process_reading()` called directly):

```
Kitchen = 30 -> 1 alert(s)
[ALERT!] 🔥 CRITICAL: SAFETY: Kitchen is 30°F - frozen pipe risk!
Kitchen = 98 -> 1 alert(s)
[ALERT!] 🔥 CRITICAL: SAFETY: Kitchen is 98°F - equipment failure risk!
Bedroom = DETECTED -> 1 alert(s)
[ALERT!] 🔥 CRITICAL: SAFETY: Smoke detected in Bedroom! Possible fire.
Kitchen = 70 -> 0 alert(s)
```

**Step 3 checkpoint** (decision logic):

```
34°F is abnormal: True
68°F is abnormal: False
98°F is abnormal: True
Motion in AWAY mode triggers alert: True
Motion in HOME mode triggers alert: False
Motion in SLEEP mode triggers alert: False
Door OPEN in SLEEP mode triggers alert: True
```

---

## 4. Final output

 a scrollable element or open in a text editor. Adjust cell output settings...

==================================================
=== HomeGuard Security System ===
==================================================
Mode: AWAY

Time: 16:21:00
[READING] Living Room Motion: DETECTED
[ALERT!] 🚨 HIGH: SECURITY: Motion detected in Living Room while in AWAY mode!
[LOG] [16:21:00] Sending notification to homeowner...
[READING] Front Door: CLOSED
[READING] Kitchen Temperature: 77°F (Outside comfort range)
[READING] Bedroom Smoke: CLEAR

Time: 16:22:00
[READING] Living Room Motion: DETECTED
[ALERT!] 🚨 HIGH: SECURITY: Motion detected in Living Room while in AWAY mode!
[LOG] [16:22:00] Sending notification to homeowner...
[READING] Front Door: OPEN
[ALERT!] 🚨 HIGH: SECURITY: Front Door opened while in AWAY mode!
[LOG] [16:22:00] Sending notification to homeowner...
[READING] Kitchen Temperature: 63°F (Outside comfort range)
[READING] Bedroom Smoke: CLEAR
[ALERT!] 🔥 CRITICAL: SECURITY: Multiple sensors triggered at once - possible break-in!
[LOG] [16:22:00] Calling emergency contact...
...
==================================================
Simulation complete!
Alerts -> CRITICAL: 1 | HIGH: 5 | MEDIUM: 0 | LOW: 0
==================================================
-----
``'
The full output of all runs (HOME and SLEEP included) is saved in the notebook.

---

## 5. Failures and limitations

1. **Failure – wrong temperature unit.** I first set the kitchen sensor to `22`, thinking in Celsius. The system uses Fahrenheit, where 22°F is below freezing, so it would have triggered a false "frozen pipe" CRITICAL alert. I changed it to 70°F. *Lesson:* sensor data needs a clear unit.
2. **Fixed limitation – unrealistic random readings.** My first version made motion, door and smoke `True` 50% of the time, so smoke was "detected" in about half the runs. I changed `generate_reading()` so dangerous events are rare (smoke 5%).
3. **Open limitation – "door left open for more than 5 minutes" is not implemented.** Each reading is independent, so the system has no memory of how long the door has been open. It would need a counter per sensor that grows each minute the door stays `OPEN` and raises a `MEDIUM` alert at 5.

---

## 6. Reusable rule for my next lab
