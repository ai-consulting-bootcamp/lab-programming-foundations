# Lab Proof: Programming Foundations (HomeGuard)

## Lab goal and artifact changed
The goal of this lab was to build a HomeGuard security system simulator in Python. I changed `homeguard_system.py`, which uses dictionaries for sensors and alerts, functions for the alert logic, and a `Sensor` class. A `run_simulation` function ties it all together.

## Code
Full code: [homeguard_system.py](homeguard_system.py)

## Run and input
I ran three scenarios with the command `python3 homeguard_system.py > output.txt`:

- `run_simulation(3, "AWAY")`
- `run_simulation(3, "SLEEP")`
- `run_simulation(5, "HOME")`

Each simulated minute, every sensor (motion, temperature, door, smoke) generates a random reading, and the system decides which alerts to raise based on the mode.

## Evidence
The full printed output of the run is in [output.txt](output.txt).

- In AWAY mode, motion and an open front door triggered HIGH security alerts, and smoke triggered a CRITICAL safety alert.
- In SLEEP mode, there were no security alerts, because security alerts only fire in AWAY mode.
- In HOME mode, a LOW comfort alert appeared when the kitchen temperature was outside 65-75°F.

## Final output
'''
--- Minute 4 ---
MOTION_001 (Living Room): True
TEMP_001 (Kitchen): 83
[ALERT!] ℹ️ LOW: COMFORT: Kitchen is 83°F, outside the comfort range (65-75°F)
DOOR_001 (Front Door): OPEN
SMOKE_001 (Bedroom): DETECTED
[ALERT!] 🔥 CRITICAL: SAFETY: Smoke detected in Bedroom, fire risk!

--- Minute 5 ---
MOTION_001 (Living Room): True
TEMP_001 (Kitchen): 82
[ALERT!] ℹ️ LOW: COMFORT: Kitchen is 82°F, outside the comfort range (65-75°F)
DOOR_001 (Front Door): CLOSED
SMOKE_001 (Bedroom): CLEAR

Simulation complete. Total alerts: 7
[LOG] [15:48:58] Simulation finished
'''
## Failure or limitation
My first version of the `Sensor` class crashed with `AttributeError: 'Sensor' object has no attribute 'read'`. The class was indented wrongly and the `read` method was missing, so Python could not find it. I fixed it by putting the class at the left edge with all methods indented inside it.

A limitation is that sensor readings are random, so a run does not always show every alert type. I sometimes had to run the program more than once to see each scenario's alert.