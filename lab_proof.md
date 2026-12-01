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

The full printed output of the run is in [output.txt](output.txt). A second run that shows the break-in alert is in [output_break_in.txt](output_break_in.txt).

- In AWAY mode, motion and an open front door triggered HIGH security alerts, smoke triggered a CRITICAL safety alert, and at 14:33 smoke with two hot rooms triggered "fire confirmed". In the second file, motion in two rooms triggered the "possible break-in" alert.
- In SLEEP mode, motion was detected and the door was opened, but there were no security alerts, because security alerts only fire in AWAY mode. Only safety alerts appeared.
- In HOME mode, LOW comfort alerts appeared when a room was outside 65-75°F. In the learning-mode run, the comfort range changed with the average temperature (for example 46-56°F).

## Evidence
The full printed output of the run is in [output.txt](output.txt).

- In AWAY mode, motion and an open front door triggered HIGH security alerts, and smoke triggered a CRITICAL safety alert.
- In SLEEP mode, there were no security alerts, because security alerts only fire in AWAY mode.
- In HOME mode, a LOW comfort alert appeared when the kitchen temperature was outside 65-75°F.

## Final output
```
=== Daily Summary Report ===
Alerts by severity:
  LOW: 10
  MEDIUM: 0
  HIGH: 1
  CRITICAL: 5
Most active sensor: TEMP_001 (6 alerts)
Time range: 14:30:00 to 14:34:00
Recommendations:
  - Critical alerts occurred: check smoke detectors and temperature control.
  - High alerts occurred: review security and equipment.
  - Comfort alerts occurred: adjust the thermostat.

Simulation complete. Total alerts: 16
```

## Failure or limitation
My first version of the `Sensor` class crashed with `AttributeError: 'Sensor' object has no attribute 'read'`. The class was indented wrongly and the `read` method was missing, so Python could not find it. I fixed it by putting the class at the left edge with all methods indented inside it.

A limitation is that sensor readings are random, so a run does not always show every alert type. I sometimes had to run the program more than once to see each scenario's alert.