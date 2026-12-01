# Lab 1 Proof: HomeGuard Security System Simulator

## Supporting Files
* **Code / Notebook:** [homeguard_system.ipynb](./homeguard_system.ipynb)

---

## 1. Run Inputs & Scenarios Tested
The simulator was executed across multiple system modes to verify security alerts, safety alerts, and comfort notifications:
* **Security & Safety Test (`AWAY` mode):** `run_simulation(duration_minutes=3, system_mode="AWAY")`
* **Comfort Notification Test (`HOME` mode):** `run_simulation(duration_minutes=3, system_mode="HOME")`
* **Night / Sleep Test (`SLEEP` mode):** `run_simulation(duration_minutes=2, system_mode="SLEEP")`

---

## 2. Evidence & Final Output

### Run A: `AWAY` Mode (Security & Critical Safety Alerts)
```text
==================================================
=== HomeGuard Security System ===
==================================================
Mode: AWAY

Time: 15:59:50
[READING] Living Room Motion: DETECTED
[ALERT!] 🚨 HIGH: SECURITY: Motion detected in Living Room while in AWAY mode!
[LOG] [15:59:50] Sending notification to homeowner...
[READING] Kitchen Temperature: 100°F (Abnormal)
[ALERT!] 🔥 CRITICAL: SAFETY: Kitchen temperature above 95°F (100°F - equipment failure risk)!
[LOG] [15:59:50] Sending notification to homeowner...
[READING] Front Door: OPEN
[ALERT!] 🚨 HIGH: SECURITY: Front Door opened while in AWAY mode!
[LOG] [15:59:50] Sending notification to homeowner...
[READING] Bedroom Smoke: DETECTED
[ALERT!] 🔥 CRITICAL: SAFETY: Smoke detected in Bedroom (fire risk)!
[LOG] [15:59:50] Sending notification to homeowner...

Time: 15:59:50
[READING] Living Room Motion: No activity
[READING] Kitchen Temperature: 73°F (Normal)
[READING] Front Door: CLOSED
[READING] Bedroom Smoke: CLEAR

==================================================
Simulation complete!
==================================================
```

### Run B: `HOME` Mode (Comfort Notifications & Suppressed Security Alerts)
```text
==================================================
=== HomeGuard Security System ===
==================================================
Mode: HOME

Time: 16:01:17
[READING] Living Room Motion: No activity
[READING] Kitchen Temperature: 81°F (Abnormal)
[ALERT!] ℹ️ LOW: COMFORT: Kitchen temperature (81°F) outside comfort range (65-75°F).
[READING] Front Door: CLOSED
[READING] Bedroom Smoke: CLEAR

Time: 16:01:18
[READING] Living Room Motion: DETECTED
[READING] Kitchen Temperature: 72°F (Normal)
[READING] Front Door: OPEN
[READING] Bedroom Smoke: CLEAR

Time: 16:01:18
[READING] Living Room Motion: DETECTED
[READING] Kitchen Temperature: 39°F (Abnormal)
[ALERT!] ℹ️ LOW: COMFORT: Kitchen temperature (39°F) outside comfort range (65-75°F).
[READING] Front Door: OPEN
[READING] Bedroom Smoke: CLEAR

==================================================
Simulation complete!
==================================================
```

---

## 3. Failure or Limitation Encountered
1. **Stateless Random Sensor Readings (No Cross-Minute Memory):** Because `generate_reading()` independently selects random values on every 1-minute iteration, the simulator cannot track multi-minute state patterns—such as detecting whether a door has remained open for `>5 minutes` in `HOME` mode or correlating simultaneous break-in events across multiple sensors in a single cycle.
2. **Jupyter Notebook `__name__ == "__main__"` & Truncated Output:** Running inside a `.ipynb` notebook executes the `__main__` block directly in the cell output, and longer simulation runs get truncated by the notebook viewer unless cell scrolling is expanded.

---

## 4. Lab Goal & Reusable Rule for Next Lab
* **Lab Goal & Artifact Changed:** Build and test the `HomeGuard` smart home security, safety, and comfort simulator in [homeguard_system.ipynb](./homeguard_system.ipynb) using Python dictionaries, conditional logic, functions, and a `Sensor` class across `AWAY`, `HOME`, and `SLEEP` modes.
* **Reusable Rule for Next Lab:** Verify dictionary keys and class attribute names against downstream functions first, and run a small checkpoint test after each code block before integrating the full program.
