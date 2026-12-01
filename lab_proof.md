# HomeGuard Security System — Lab Proof

## Code/Workflow 
Python Notebook: [HomeGuard Notebook](homeguard_system.ipynb)

## Input, Output, Evidence
### Input
run_simulation(duration_minutes=3, system_mode="AWAY")
run_simulation(duration_minutes=3, system_mode="HOME")
run_simulation(duration_minutes=3, system_mode="SLEEP")

### Final Output
#### Mode: Away
```text
==================================================
=== HomeGuard Security System ===
==================================================
Mode: AWAY

Time: 17:40:26
[READING] Living Room Motion: No activity
[READING] Kitchen Temperature: 33°F (Abnormal)
[ALERT!] 🔥 CRITICAL: Safety alert at Kitchen: temperature -> 33
[LOG] [17:40:26] Sending notification to homeowner...
[READING] Front Door: OPEN
[ALERT!] 🚨 HIGH: Security alert at Front Door: door -> OPEN
[LOG] [17:40:26] Sending notification to homeowner...
[READING] Bedroom Smoke: DETECTED
[ALERT!] 🔥 CRITICAL: Safety alert at Bedroom: smoke -> DETECTED
[LOG] [17:40:26] Sending notification to homeowner...

Time: 17:40:26
[READING] Living Room Motion: DETECTED
[ALERT!] 🚨 HIGH: Security alert at Living Room: motion -> True
[LOG] [17:40:26] Sending notification to homeowner...
[READING] Kitchen Temperature: 59°F (Abnormal)
[READING] Front Door: CLOSED
[READING] Bedroom Smoke: CLEAR
...

==================================================
Simulation complete!
==================================================
```
#### Mode: Home
```text
==================================================
=== HomeGuard Security System ===
==================================================
Mode: HOME

Time: 18:09:40
[READING] Living Room Motion: DETECTED
[READING] Kitchen Temperature: 74°F (Normal)
[READING] Front Door: CLOSED
[READING] Bedroom Smoke: DETECTED
[ALERT!] 🔥 CRITICAL: Safety alert at Bedroom: smoke -> DETECTED
[LOG] [18:09:40] Sending notification to homeowner...

Time: 18:09:41
[READING] Living Room Motion: No activity
[READING] Kitchen Temperature: 83°F (Abnormal)
[ALERT!] ℹ️ LOW: Comfort notification at Kitchen: temperature -> 83
[READING] Front Door: CLOSED
[READING] Bedroom Smoke: DETECTED
[ALERT!] 🔥 CRITICAL: Safety alert at Bedroom: smoke -> DETECTED
[LOG] [18:09:41] Sending notification to homeowner...

Time: 18:09:41
[READING] Living Room Motion: No activity
...

==================================================
Simulation complete!
==================================================
```

#### Mode: Sleep
```text
==================================================
=== HomeGuard Security System ===
==================================================
Mode: SLEEP

Time: 18:09:44
[READING] Living Room Motion: No activity
[READING] Kitchen Temperature: 66°F (Normal)
[READING] Front Door: OPEN
[READING] Bedroom Smoke: DETECTED
[ALERT!] 🔥 CRITICAL: Safety alert at Bedroom: smoke -> DETECTED
[LOG] [18:09:44] Sending notification to homeowner...

Time: 18:09:44
[READING] Living Room Motion: DETECTED
[READING] Kitchen Temperature: 41°F (Abnormal)
[READING] Front Door: OPEN
[READING] Bedroom Smoke: CLEAR

Time: 18:09:45
[READING] Living Room Motion: No activity
[READING] Kitchen Temperature: 62°F (Abnormal)
[READING] Front Door: CLOSED
[READING] Bedroom Smoke: CLEAR

==================================================
Simulation complete!
==================================================
```

### Evidence
The simulation accurately read and formatted all four sensors across multiple time steps, triggering `CRITICAL` safety alerts (`temperature -> 33`, `smoke -> DETECTED`), `HIGH` security alerts in `AWAY` mode (`motion -> True`, `door -> OPEN`), `LOW` comfort notifications in `HOME` mode (`temperature -> 83`), and homeowner notification logs.

### Failure or Limitation
In Step 3, calling `should_trigger_security_alert` raised a `NameError: name 'sensor_type' is not defined` because `sensor_type` was referenced directly instead of extracting `sensor["type"]` from the sensor dictionary first ([Step 3 Error](./Step%203%20Checkpoint%20Error.png)).

In Step 4, testing `process_reading(test_sensor, True, "AWAY")` produced no alert output because the function was missing its `return alerts` statement at the end ([Step 4 Missing Alert](./Step%204%20Missing%20Alert.png)).