# Lab Proof: HomeGuard Programming Foundations

## 1. Lab goal and file changed
Goal: build a simulator for a smart home security system that reads sensors and raises alerts. File: `homeguard_system.ipynb`.

## 2. One run and its evidence
Run: Step 1 setup cell, then `print(current_mode)`. Evidence: the cell ran with no error and printed AWAY.

![Step 1 setup](proof_images/step1_setup.png)

Checkpoints for the other steps (each screenshot shows the lab's checkpoint code and its output):
- Step 2, data structures: 4 sensors created. ![Step 2 sensors](proof_images/step2_sensors.png)
- Step 3, if/else logic: the four test prints gave True, False, True, False. ![Step 3 tests](proof_images/step3_tests.png)
- Step 4, functions: a reading was generated, processed and an alert was shown. ![Step 4 processing](proof_images/step4_processing.png)
- Step 5, Sensor class: `read()`, `isAbnormal()`, `reset()` and printing a sensor all worked. ![Step 5 class](proof_images/step5_class.png)

## 3. Final output
Run: `run_simulation(duration_minutes=3, system_mode="AWAY")`

![Step 6 simulation](proof_images/step6_simulation.png)

```text
==================================================
=== HomeGuard Security System ===
==================================================
Mode: AWAY


Time: 17:37:12
[READING] Living Room Motion: DETECTED
[ALERT!] 🚨 HIGH: SECURITY: Living Room motion detected while in AWAY mode!
[LOG] [17:37:12] Sending notification to homeowner...
[READING] Kitchen Temperature: 38°F (Abnormal)
[READING] Front Door: CLOSED
[READING] Bedroom Smoke: CLEAR

Time: 17:37:12
[READING] Living Room Motion: DETECTED
[ALERT!] 🚨 HIGH: SECURITY: Living Room motion detected while in AWAY mode!
[LOG] [17:37:12] Sending notification to homeowner...
[READING] Kitchen Temperature: 79°F (Abnormal)
[READING] Front Door: CLOSED
[READING] Bedroom Smoke: CLEAR

Time: 17:37:13
[READING] Living Room Motion: No activity
[READING] Kitchen Temperature: 84°F (Abnormal)
[READING] Front Door: CLOSED
[READING] Bedroom Smoke: DETECTED
[ALERT!] 🔥 CRITICAL: Smoke detected in Bedroom
[LOG] [17:37:13] Sending notification to homeowner...

==================================================
Simulation complete!
==================================================
```

### Step 7: HOME mode test
Run: `run_simulation(duration_minutes=2, system_mode="HOME")`

Result: in HOME mode, motion and an open door raise no security alert. Temperatures outside 65-75°F raise LOW comfort alerts. Smoke still raises a CRITICAL alert.

![Step 7 HOME run](proof_images/step7_home.png)

```text
==================================================
=== HomeGuard Security System ===
==================================================
Mode: HOME


Time: 18:01:54
[READING] Living Room Motion: DETECTED
[READING] Kitchen Temperature: 59°F (Abnormal)
[ALERT!] ℹ️ LOW: Temperature outside comfort range in Kitchen: 59°F
[READING] Front Door: OPEN
[READING] Bedroom Smoke: CLEAR

Time: 18:01:54
[READING] Living Room Motion: No activity
[READING] Kitchen Temperature: 51°F (Abnormal)
[ALERT!] ℹ️ LOW: Temperature outside comfort range in Kitchen: 51°F
[READING] Front Door: OPEN
[READING] Bedroom Smoke: DETECTED
[ALERT!] 🔥 CRITICAL: Smoke detected in Bedroom
[LOG] [18:01:54] Sending notification to homeowner...

==================================================
Simulation complete!
==================================================
```

## 4. One failure or limitation
Failure: I put # before the opening `"""`, so Python treated the line as a comment and gave "unterminated triple-quoted string literal". I removed the #.

Limitation: the readings are random. Smoke and open doors show up much more often than in a real home, and one run may not show every alert type. The "door open for more than 5 minutes" rule is not implemented.

## 5. One reusable rule for my next lab
Run each step's checkpoint before moving on, so errors show up where they start.


