# HomeGuard Security System Simulator — Lab Proof

**Author:** Soma Deb Das

**Course:** Ironhack AI Consulting & Integration

**Lab:** Programming Foundations

## 1. Project Overview

The HomeGuard Security System Simulator is a Python-based
prototype that monitors motion, temperature, door and
smoke sensors and generates security, safety and comfort
alerts based on predefined conditions.

## 2. Source Code

[Complete HomeGuard Jupyter Notebook](homeguard_system.ipynb)

## 3. Implementation

All seven core programming steps were implemented:

- Step 1: Project setup and configuration
- Step 2: Sensor and alert dictionaries
- Step 3: Conditional logic and threshold checks
- Step 4: Functions for reading generation and alert processing
- Step 5: Sensor class and object-oriented programming
- Step 6: Integrated security system simulator
- Step 7: System testing and validation

## 4. Simulation Input and Output

The enhanced simulator was executed using:

```python
simulation_alerts = run_simulation(
    duration_minutes=10,
    system_mode="AWAY"
)
```

The simulator processes four sensors during each cycle
and displays timestamped readings, alerts, simulated
homeowner notifications and the total recorded alerts.

The generated alerts are stored in an event log.

## 5. Testing and Validation

The following functionality was tested:

- Security alerts in AWAY mode
- Safety alerts for extreme temperatures and smoke
- Comfort notifications in HOME mode
- Temperature threshold boundaries
- Normal operating conditions
- 18 automated assertions

The Jupyter kernel was restarted and all notebook cells
were executed sequentially using Run All.

The complete notebook executed without errors.

## 6. Failure Encountered and Resolution

During event log testing, the following error occurred:

`NameError: name 'simulation_alerts' is not defined`

### Root Cause

The event log cell was executed before the simulation
results were assigned to the required variable.

### Resolution

The simulator function was executed first, followed by
the simulation call that stored the returned alerts.
The event log cell then executed successfully.

### Learning

Dependent Jupyter Notebook cells must be executed in
the correct sequence.

### Limitations

- Sensor readings are randomly generated.
- Notifications are simulated.
- Event logs are stored in memory.
- Simultaneous security triggers and prolonged door
  openings were implemented but not separately tested
  using controlled integration tests.


## 7. Evidence and Screenshots


### Screenshot 1

![Evidence 01](screenshots/Screenshot%202026-12-01%20at%2015.18.10.png)

### Screenshot 2

![Evidence 02](screenshots/Screenshot%202026-12-01%20at%2015.22.49.png)

### Screenshot 3

![Evidence 03](screenshots/Screenshot%202026-12-01%20at%2015.24.11.png)

### Screenshot 4

![Evidence 04](screenshots/Screenshot%202026-12-01%20at%2015.29.08.png)

### Screenshot 5

![Evidence 05](screenshots/Screenshot%202026-12-01%20at%2015.31.28.png)

### Screenshot 6

![Evidence 06](screenshots/Screenshot%202026-12-01%20at%2015.32.09.png)

### Screenshot 7

![Evidence 07](screenshots/Screenshot%202026-12-01%20at%2015.49.19.png)

### Screenshot 8

![Evidence 08](screenshots/Screenshot%202026-12-01%20at%2015.53.29.png)

### Screenshot 9

![Evidence 09](screenshots/Screenshot%202026-12-01%20at%2015.55.04.png)

### Screenshot 10

![Evidence 10](screenshots/Screenshot%202026-12-01%20at%2015.56.11.png)

### Screenshot 11

![Evidence 11](screenshots/Screenshot%202026-12-01%20at%2016.02.00.png)

### Screenshot 12

![Evidence 12](screenshots/Screenshot%202026-12-01%20at%2016.02.38.png)

### Screenshot 13

![Evidence 13](screenshots/Screenshot%202026-12-01%20at%2016.03.16.png)

### Screenshot 14

![Evidence 14](screenshots/Screenshot%202026-12-01%20at%2016.08.17.png)

### Screenshot 15

![Evidence 15](screenshots/Screenshot%202026-12-01%20at%2016.18.03.png)

### Screenshot 16

![Evidence 16](screenshots/Screenshot%202026-12-01%20at%2016.22.31.png)

### Screenshot 17

![Evidence 17](screenshots/Screenshot%202026-12-01%20at%2016.24.49.png)

### Screenshot 18

![Evidence 18](screenshots/Screenshot%202026-12-01%20at%2016.28.29.png)

### Screenshot 19

![Evidence 19](screenshots/Screenshot%202026-12-01%20at%2016.29.36.png)

### Screenshot 20

![Evidence 20](screenshots/Screenshot%202026-12-01%20at%2016.30.13.png)

### Screenshot 21

![Evidence 21](screenshots/Screenshot%202026-12-01%20at%2016.31.20.png)

### Screenshot 22

![Evidence 22](screenshots/Screenshot%202026-12-01%20at%2016.46.45.png)

### Screenshot 23

![Evidence 23](screenshots/Screenshot%202026-12-01%20at%2016.47.07.png)

---

All supporting screenshots are also available in the
[Screenshots folder](screenshots/).

## 8. Actual Simulation Output

### Three-Minute AWAY Mode Verification

Following the AI reviewer's feedback, the actual
simulation output is included below to demonstrate
three consecutive monitoring cycles.

### Simulation Input

```python
review_alerts = run_simulation(
    duration_minutes=3,
    system_mode="AWAY"
)
```

### Observed Output

==================================================
=== HomeGuard Security System ===
==================================================
Mode: AWAY
Duration: 3 minutes

Minute 1 of 3
Time: 17:49:54
[READING] Living Room Motion: No activity
[READING] Kitchen Temperature: 94°F (Outside comfort range)
[READING] Front Door: OPEN
[ALERT!] 🚨 HIGH: SECURITY: Front Door opened while in AWAY mode!
[LOG] [17:49:54] Sending notification to homeowner...
[READING] Bedroom Smoke: DETECTED
[ALERT!] 🔥 CRITICAL: SAFETY: Smoke detected in Bedroom! Fire risk.
[LOG] [17:49:54] Sending notification to homeowner...

Minute 2 of 3
Time: 17:50:54
[READING] Living Room Motion: No activity
[READING] Kitchen Temperature: 33°F (Safety risk)
[ALERT!] 🔥 CRITICAL: SAFETY: Low temperature in Kitchen! Frozen pipe risk.
[LOG] [17:50:54] Sending notification to homeowner...
[READING] Front Door: OPEN
[ALERT!] 🚨 HIGH: SECURITY: Front Door opened while in AWAY mode!
[LOG] [17:50:54] Sending notification to homeowner...
[READING] Bedroom Smoke: DETECTED
[ALERT!] 🔥 CRITICAL: SAFETY: Smoke detected in Bedroom! Fire risk.
[LOG] [17:50:54] Sending notification to homeowner...

Minute 3 of 3
Time: 17:51:54
[READING] Living Room Motion: DETECTED
[ALERT!] 🚨 HIGH: SECURITY: Motion detected in Living Room while in AWAY mode!
[LOG] [17:51:54] Sending notification to homeowner...
[READING] Kitchen Temperature: 53°F (Outside comfort range)
[READING] Front Door: OPEN
[ALERT!] 🚨 HIGH: SECURITY: Front Door opened while in AWAY mode!
[LOG] [17:51:54] Sending notification to homeowner...
[READING] Bedroom Smoke: CLEAR
[ALERT!] 🔥 CRITICAL: SECURITY: Multiple sensors triggered! Possible break-in.
[LOG] [17:51:54] Sending urgent notification to homeowner...

==================================================
Simulation complete!
Total alerts recorded: 8

### Verification

The simulation demonstrates three consecutive time
iterations, sensor reading generation, conditional
alert processing, timestamped notifications and
successful simulation completion.

## 9. Controlled Integration Testing

Following the AI reviewer's optional recommendation,
a deterministic integration test was implemented
to verify simultaneous security triggers and prolonged
door openings.

### Test Configuration

| Parameter | Value |
|---|---|
| System mode | AWAY |
| Duration | 6 simulated minutes |
| Motion | DETECTED |
| Temperature | 70°F |
| Front door | OPEN |
| Smoke | CLEAR |
| Testing method | unittest.mock.patch.object |

Fixed sensor readings were supplied for all six
simulation cycles to eliminate randomness and
ensure reproducible results.

### Actual Test Results

| Test criterion | Expected | Actual | Result |
|---|---:|---:|---|
| Motion security alerts | 6 | 6 | PASS |
| Door security alerts | 6 | 6 | PASS |
| Combined CRITICAL alerts | 6 | 6 | PASS |
| Prolonged door-opening alerts | 1 | 1 | PASS |
| Temperature alerts | 0 | 0 | PASS |
| Smoke alerts | 0 | 0 | PASS |
| Total alerts | 19 | 19 | PASS |

### Actual Observed Output

```text
Minute 6 of 6
Time: 17:57:02
[READING] Living Room Motion: DETECTED
[ALERT!] 🚨 HIGH: SECURITY: Motion detected in Living Room while in AWAY mode!
[LOG] [17:57:02] Sending notification to homeowner...
[READING] Kitchen Temperature: 70°F (Normal)
[READING] Front Door: OPEN
[ALERT!] 🚨 HIGH: SECURITY: Front Door opened while in AWAY mode!
[LOG] [17:57:02] Sending notification to homeowner...
[ALERT!] ⚠️ MEDIUM: COMFORT: Front Door left open for more than 5 minutes!
[READING] Bedroom Smoke: CLEAR
[ALERT!] 🔥 CRITICAL: SECURITY: Multiple sensors triggered! Possible break-in.
[LOG] [17:57:02] Sending urgent notification to homeowner...

==================================================
Simulation complete!
Total alerts recorded: 19
==================================================

=== CONTROLLED TEST RESULTS ===
Combined security alerts: 6
Extended door alerts: 1
PASS: Simultaneous security detection
PASS: Prolonged door-opening detection
```

### Conclusion

All six simulation cycles completed successfully.

The simultaneous motion and door activity generated
six combined CRITICAL security alerts.

The prolonged door-opening alert was correctly
generated during the sixth simulation cycle.

Both automated assertions passed successfully,
confirming deterministic and reproducible behaviour.

All 19 recorded alerts matched the expected results.