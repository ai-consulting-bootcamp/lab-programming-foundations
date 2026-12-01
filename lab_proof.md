# Lab Proof: HomeGuard Security System Simulator

**Lab:** Programming Foundation Exercises
**Author:** Anca Irimia

## Lab goal and artifact

**Goal:** build a HomeGuard simulator that reads motion, door, temperature and smoke sensors, checks them against thresholds and the system mode (HOME / AWAY / SLEEP), and triggers security, safety and comfort alerts.

**Artifact I changed:** [homeguard_system.ipynb](homeguard_system.ipynb), the notebook with Steps 1–7, run top to bottom.

## Files

| File | What it is |
|---|---|
| [homeguard_system.ipynb](homeguard_system.ipynb) | Main submission: the notebook with Steps 1–7, already run, outputs included |
| [error.png](error.png) | Screenshot of the error I hit while building it (see the last section) |

## What the code does

| Step | Implementation |
|---|---|
| 1. Setup | Imports `random` and `datetime`, defines modes, severities and thresholds (35°F, 95°F, 65–75°F, door open > 5 min) |
| 2. Data structures | `create_sensor()` and `create_alert()` return dictionaries; the Peterson home has 4 sensors in a list |
| 3. If/else logic | `check_temperature()`, `check_motion()`, `check_door()`, `check_smoke()`, `check_break_in()`; `is_abnormal()` routes a reading to the right check |
| 4. Functions | `generate_reading()`, `format_reading()`, `process_reading()`, `trigger_alert()`, `log_event()` |
| 5. Class | `Sensor` with `read()`, `isAbnormal()`, `reset()`; `to_dict()` lets it reuse the Step 3 checks |
| 6. Integration | `run_simulation(mode, minutes, start, script, seed)`: simulated clock, one round per minute, output in the sample format |
| 7. Testing | Security, Safety and Comfort scenarios with forced readings and `assert` checks, plus one random run per mode |

How the rules depend on the mode:

| Situation | HOME | AWAY | SLEEP |
|---|---|---|---|
| Motion | normal | HIGH security | MEDIUM security |
| Door opens | normal | HIGH security | MEDIUM security |
| Motion + door at the same time | normal | CRITICAL (possible break-in) | MEDIUM ×2 |
| Temperature < 35°F / > 95°F | CRITICAL / HIGH safety | same | same |
| Smoke | CRITICAL safety | same | same |
| Temperature outside 65–75°F | LOW comfort | — | — |
| Door open > 5 minutes | LOW comfort | LOW comfort | LOW comfort |

## Rubric checklist

Where each criterion from [rubric.md](rubric.md) is covered:

| # | Criterion | Where to find it |
|---|---|---|
| 1 | If/else on sensor thresholds and system modes | Step 3: `check_temperature`, `check_motion`, `check_door`, `check_smoke`, `check_break_in` |
| 2 | Dictionaries for sensors, alerts and system state | Step 2: `create_sensor`, `create_alert`, `sensors` list; Step 1: `current_mode`, thresholds |
| 3 | Functions to generate/process readings and trigger alerts | Step 4: `generate_reading`, `process_reading`, `trigger_alert`, `log_event` |
| 4 | `Sensor` class with properties and methods | Step 5: `Sensor` with `read()`, `isAbnormal()`, `reset()`, `name` property |
| 5 | All components integrated in a simulator | Step 6: `run_simulation()` uses the class, the checks, the alerts and the log |
| 6 | Code runs without errors | Notebook run top to bottom (Restart + Run All) with outputs saved |
| 7 | All sensors read and processed | Every round reads motion, door, temperature and smoke (Step 6 output) |
| 8 | Alerts triggered correctly | Step 7: three scenario tests with `assert` checks, all passed |
| 9 | Output matches the sample | Step 7a output at 14:30–14:31 is identical to the lab sample |
| 10 | Comments explaining each section | Markdown cell before each step, docstrings and inline comments, one-sentence note after each code cell |
| 11–17 | Steps 1–7 | One section per step in the notebook, each with its own checkpoint |

## One run: input and evidence

**Input:** Security test, AWAY mode, 4 simulated minutes from 14:30. Forced readings: the front door opens at 14:31, closes at 14:32, then at 14:33 the door opens again while the living room detects motion.

```python
run_simulation(mode="AWAY", minutes=4, start="14:30:00",
    script={0: {"TMP-01": 68},
            1: {"DOR-01": True,  "MOT-01": False, "TMP-01": 68, "SMK-01": False},
            2: {"DOR-01": False, "MOT-01": False, "TMP-01": 68, "SMK-01": False},
            3: {"DOR-01": True,  "MOT-01": True,  "TMP-01": 68, "SMK-01": False}})
```

**Output (evidence):**

```
=== HomeGuard Security System ===
Time: 14:30:00
Mode: AWAY

[READING] Living Room Motion: No activity
[READING] Front Door: CLOSED
[READING] Kitchen Temperature: 68°F (Normal)
[READING] Bedroom Smoke: CLEAR

Time: 14:31:00
[READING] Front Door: OPENED
[ALERT!] 🚨 HIGH: SECURITY: Front Door opened while in AWAY mode!
[LOG] [14:31:00] Sending notification to homeowner...

Time: 14:32:00
[READING] Front Door: CLOSED

Time: 14:33:00
[READING] Living Room Motion: Motion detected
[ALERT!] 🚨 HIGH: SECURITY: Motion detected in Living Room while in AWAY mode!
[LOG] [14:33:00] Sending notification to homeowner...
[READING] Front Door: OPENED
[ALERT!] 🚨 HIGH: SECURITY: Front Door opened while in AWAY mode!
[LOG] [14:33:00] Sending notification to homeowner...
[ALERT!] 🚨 CRITICAL: SECURITY: Multiple sensors triggered at once - possible break-in!
[LOG] [14:33:00] Sending notification to homeowner...

=== Simulation finished: 4 alert(s) ===
✅ Security test passed: 4 alerts
```

The first two minutes match the sample output in the lab exactly.

## Final output: all tests

| Test | Mode | What was forced | Alerts raised | Result |
|---|---|---|---|---|
| Security | AWAY | door opens; then door + motion together | 2× HIGH door/motion, 1× HIGH door, 1× CRITICAL break-in | ✅ passed |
| Safety | HOME | kitchen 30°F, then 100°F, then smoke | CRITICAL frozen pipes, HIGH equipment failure, CRITICAL smoke | ✅ passed |
| Comfort | HOME | kitchen 78°F, door open for 6 minutes, motion | LOW comfort temperature, LOW door open 6 min, **no** security alerts | ✅ passed |
| Random run, same readings (seed 42) | HOME / AWAY / SLEEP | nothing forced | 1 / 3 / 3 alerts | mode changes the outcome |

All cells run without errors from a clean start (Restart + Run All).

## One failure or limitation I hit

**Failure 1 (error):** [error.png](error.png)

- **Symptom:** Step 6 printed the 14:30 readings, then stopped with `NameError: name 'timedelta' is not defined`.
- **Two possible causes:** (1) `timedelta` was never imported; (2) Step 1 was not re-run after a change, so the kernel did not know the name.
- **Smallest check:** I looked at the import line in Step 1. It was still the template version, `from datetime import datetime`.
- **Fix:** changed it to `from datetime import datetime, timedelta`, re-ran Step 1, then Step 6. The simulation finished with 2 alerts.

**Failure 2 (wrong output):** in the first full run, the Comfort test printed `Kitchen Temperature: 78°F (Normal)` and, right below it, a LOW comfort alert saying 78°F is outside the comfort range. The label only knew the safety limits (35°F / 95°F), not the mode. I fixed it by passing the mode to `format_reading()`, so in HOME mode the reading now says `78°F (Outside comfort range)`.

I also had to stop repeated alerts: a problem that lasts several minutes (like 78°F) would otherwise raise the same alert every minute. The simulator remembers which problems were already reported and only alerts again when something new happens.

**Limitation:** the clock is simulated (one round = one minute) and readings are random, so the "door open > 5 minutes" rule counts rounds rather than real time. A real system would use the timestamps sent by the sensors and would need real hardware, network delays and sensor failures handled.

## Reusable rule for my next lab

When I copy code into a template, I check the imports first, then use **Restart + Run All** before submitting. A notebook can work cell by cell and still fail from a clean start.
