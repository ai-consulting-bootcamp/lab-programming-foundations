# Lab Proof – HomeGuard Security System

## Program

- **Path:** [`homeguard_system.py`](./homeguard_system.py)
- **Run command:** `python homeguard_system.py` (Python 3, no extra packages)
- **Full output:** [`sample_output.txt`](./sample_output.txt)

The output is **deterministic**: the fixed cases set sensor values by hand, and the
simulation uses `random.seed(4)`, so every run prints exactly the same thing.

## How the code works

Each sensor is a `Sensor` object (Step 5) that can `read()` a random value, check itself
with `isAbnormal(mode)` and `reset()`. `check_sensor()` uses if/elif/else to compare the
reading against thresholds (35°F, 95°F, comfort range 65–75°F) and against the system mode
(HOME / AWAY / SLEEP). Alerts and the system state (mode, alert list, log) are stored as
dictionaries. `run_simulation()` loops over 1-minute time steps, reads all sensors,
triggers and logs alerts.

## Output from the fixed cases

```
=== Fixed test cases ===

[TEST] Security test, mode AWAY
[READING] Front Door: OPENED
[ALERT!] 🚨 HIGH: SECURITY: Front Door opened while in AWAY mode!
[LOG] [09:00:00] Sending notification to homeowner...

[TEST] Security test, mode HOME
[READING] Front Door: OPENED

[TEST] Security test, mode SLEEP
[READING] Front Door: OPENED
[ALERT!] 🚨 MEDIUM: SECURITY: Front Door opened while in SLEEP mode!
[LOG] [09:00:00] Sending notification to homeowner...

[TEST] Safety test, mode HOME
[READING] Kitchen Temperature: 30°F (Out of range)
[ALERT!] 🚨 CRITICAL: SAFETY: Kitchen Temperature at 30°F - frozen pipe risk!
[LOG] [09:00:00] Sending notification to homeowner...

[TEST] Safety test, mode AWAY
[READING] Kitchen Temperature: 100°F (Out of range)
[ALERT!] 🚨 CRITICAL: SAFETY: Kitchen Temperature at 100°F - equipment failure risk!
[LOG] [09:00:00] Sending notification to homeowner...

[TEST] Safety test, mode SLEEP
[READING] Bedroom Smoke: DETECTED
[ALERT!] 🚨 CRITICAL: SAFETY: Smoke detected in Bedroom! Fire risk!
[LOG] [09:00:00] Sending notification to homeowner...

[TEST] Comfort test, mode HOME
[READING] Kitchen Temperature: 80°F (Out of range)
[ALERT!] 🚨 LOW: COMFORT: Kitchen Temperature at 80°F is outside comfort range (65-75°F)
[LOG] [09:00:00] Sending notification to homeowner...

[TEST] Comfort test, mode AWAY
[READING] Kitchen Temperature: 80°F (Out of range)

[TEST] Edge case: two security sensors at once, mode AWAY
[READING] Living Room Motion: Motion detected
[ALERT!] 🚨 HIGH: SECURITY: Motion detected in Living Room while in AWAY mode!
[LOG] [09:00:00] Sending notification to homeowner...
[READING] Front Door: OPENED
[ALERT!] 🚨 HIGH: SECURITY: Front Door opened while in AWAY mode!
[LOG] [09:00:00] Sending notification to homeowner...
[ALERT!] 🚨 CRITICAL: SECURITY: 2 security sensors triggered at once - possible break-in!
[LOG] [09:00:00] Sending notification to homeowner...
```

## Simulation output (AWAY mode, 3 time iterations)

```
=== HomeGuard Security System ===
Mode: AWAY

Time: 14:30:00
[READING] Living Room Motion: No activity
[READING] Front Door: OPENED
[ALERT!] 🚨 HIGH: SECURITY: Front Door opened while in AWAY mode!
[LOG] [14:30:00] Sending notification to homeowner...
[READING] Kitchen Temperature: 64°F (Out of range)
[READING] Bedroom Smoke: CLEAR
[READING] Kids Bedroom Smoke: DETECTED
[ALERT!] 🚨 CRITICAL: SAFETY: Smoke detected in Kids Bedroom! Fire risk!
[LOG] [14:30:00] Sending notification to homeowner...

Time: 14:31:00
[READING] Living Room Motion: No activity
[READING] Front Door: CLOSED
[READING] Kitchen Temperature: 61°F (Out of range)
[READING] Bedroom Smoke: CLEAR
[READING] Kids Bedroom Smoke: CLEAR

Time: 14:32:00
[READING] Living Room Motion: No activity
[READING] Front Door: CLOSED
[READING] Kitchen Temperature: 28°F (Out of range)
[ALERT!] 🚨 CRITICAL: SAFETY: Kitchen Temperature at 28°F - frozen pipe risk!
[LOG] [14:32:00] Sending notification to homeowner...
[READING] Bedroom Smoke: CLEAR
[READING] Kids Bedroom Smoke: CLEAR
```

HOME and SLEEP runs with the same seed are in `sample_output.txt`. They show the same
readings but different decisions (e.g. 64°F gives a COMFORT alert only in HOME mode).

## Edge case: several security sensors at the same time

One motion alert alone can be a false alarm (a pet, a curtain). Motion **and** an opened
door in the same minute while the house is AWAY is a much stronger signal of a break-in.
`check_break_in()` counts the SECURITY alerts per time step and escalates to a
**CRITICAL** "possible break-in" alert when there are 2 or more. This matters because the
homeowner should be able to tell "check your camera" apart from "call the police".

> **Note on scope:** `check_break_in()` implements the required System Requirement
> "Multiple sensors triggered simultaneously (possible break-in)". It was not built as a
> bonus challenge. I did not attempt the Bonus Challenges (1–4).

## Design choice: one source of truth for the mode

While testing I changed `system_state["mode"]` to `"HOME"`, but still got AWAY alerts. The
test passed the mode as fixed text (`process_sensor(sensor, "AWAY", now)`) and ignored
`system_state`. I fixed it so that everything reads the mode from `system_state["mode"]`.
Now the mode is set in exactly one place, and the program cannot disagree with itself.

## Screenshots

1. **Step 3 – if/else and modes:** the kitchen at 80°F gives no alert in AWAY mode, but a
   LOW COMFORT alert in HOME mode.
   ![Step 3 test](screenshots/01_step3_if_else_away_vs_home.png)
2. **The mode bug (before the fix):** `system_state` said HOME, but the test still passed
   `"AWAY"` (line 158), so the AWAY door alert still appeared.
   ![Mode bug](screenshots/02_mode_bug_hardcoded_away.jpg)
3. **Final program:** end of the full run (SLEEP mode, 3 time steps), 19 alerts in total.
   ![Final run](screenshots/03_final_run_sleep_mode.jpg)

## Not implemented

- "Door left open for > 5 minutes" – door readings are random each minute, so this would
  need a counter per door; left out for time.

## AI usage

I used Claude Code as a step-by-step tutor: it explained concepts and proposed code for
each step. I ran and modified every step myself (extra sensor, threshold
predictions, HOME/AWAY tests, fixing the mode bug and a syntax error).
