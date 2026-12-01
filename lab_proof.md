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