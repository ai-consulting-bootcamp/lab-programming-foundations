# Lab Proof – HomeGuard Security System

Screenshots documenting the development and testing process
are included in the project folder.

[Screenshots documenting the development and testing process](./screenshots/)

## 1. Lab Goal and Artifact

The goal was to develop a Python simulator for a smart home
monitoring system that detects security, safety and comfort issues.

Project file: [homeguard_system.ipynb](./homeguard_system.ipynb)

## 2. Test Input and Evidence

I tested the system in HOME, AWAY and SLEEP modes.

I also performed a controlled seven-minute simulation in AWAY
mode using the following sensor readings:

- Motion: True
- Temperature: 70°F
- Front door: OPEN
- Smoke: CLEAR

The controlled test and its output are included in Step 7
of the notebook.

## 3. Final Output

The controlled simulation produced:

- Seven CRITICAL possible break-in alerts.
- One MEDIUM door-open notification at minute six.
- No temperature or smoke alerts.
- Successful completion of the simulation.

## 4. Failure or Limitation

Random sensor readings made it difficult to reproduce
specific scenarios, such as a door remaining open for
more than five minutes.

I addressed this by adding a controlled test with
predefined sensor readings.

## 5. Reusable Rule

Test individual functions before combining them into
a larger system. Use controlled inputs to test specific
scenarios instead of relying only on random data.
