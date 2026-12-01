# HomeGuard Security System — Lab Proof

**Author:** Judit Onodi  
**Project:** Programming Foundation Exercises — HomeGuard  
**Main artifact:** `homeguard_system.ipynb`

## 1. Lab Goal

The objective of this lab was to develop a Python-based smart home monitoring simulator for the Peterson family's vacation home.

The system monitors four sensor types:
- Motion sensors
- Temperature sensors
- Door sensors
- Smoke detectors

The simulator generates readings, identifies abnormal conditions, triggers appropriate alerts and logs important events.

## 2. Implementation

All seven lab steps were completed:

| Step | Description | Status |
|---|---|---|
| 1 | Project setup and imports | Completed |
| 2 | Sensor and alert dictionaries | Completed |
| 3 | Conditional logic and abnormal-reading checks | Completed |
| 4 | Reading generation, processing, alerts and event logging | Completed |
| 5 | Sensor class and methods | Completed |
| 6 | Integrated simulation | Completed |
| 7 | Security, safety and comfort testing | Completed |

The implementation uses Python dictionaries, functions, conditional statements and a `Sensor` class.

## 3. Test Inputs and Evidence

The following controlled tests were performed:

### Test 1 — Security
- Input: Motion detected (`True`).
- System mode: `AWAY`.
- Expected result: HIGH security alert.
- Result: Successful.

### Test 2 — Temperature Safety
- Input: Temperature of 30°F.
- Expected result: CRITICAL safety alert for low temperature and frozen pipe risk.
- Result: Successful.

### Test 3 — Smoke Safety
- Input: Smoke status `DETECTED`.
- Expected result: CRITICAL fire-safety alert.
- Result: Successful.

### Test 4 — Comfort
- Input: Temperature of 60°F.
- System mode: `HOME`.
- Expected result: LOW comfort notification.
- Result: Successful.

### Full Simulation
The complete simulator was also tested using:

`run_simulation(duration_minutes=2, system_mode="HOME")`

The simulation generated readings for all four sensors and displayed the relevant alerts.

**Evidence files:**
- [Controlled test results](evidence_tests.png)
- [HOME simulation output](evidence_home_simulation.png)

## 4. Final Output

The HomeGuard simulator successfully:
- Generated readings for all four sensor types.
- Detected abnormal temperature, motion, door and smoke readings.
- Triggered security alerts in AWAY mode.
- Triggered critical safety alerts for abnormal temperatures and detected smoke.
- Generated comfort notifications in HOME mode.
- Logged high-priority notifications.
- Completed the integrated simulation without errors.

All four controlled tests produced the expected alerts.

## 5. Failure or Limitation Encountered

During testing, a `NameError` occurred because the function `should_trigger_security_alert()` was not defined in the active Jupyter session.

The issue was resolved by executing the Step 3 function-definition cell before running the Step 4 checkpoint.

One limitation is that sensor readings are randomly generated. Consequently, the results of a simulation can vary between runs. Controlled tests with fixed inputs were used to verify the expected alert behaviour.

## 6. Reusable Rule for the Next Lab

In Jupyter Notebook, always execute function-definition cells before running cells that depend on those functions.

Test individual components with predictable inputs before integrating them into a complete program. This makes errors easier to identify and resolve.