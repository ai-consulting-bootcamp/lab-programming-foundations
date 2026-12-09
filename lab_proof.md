# HomeGuard Security System — Lab Proof

## 1. Project Overview

A HomeGuard security system simulator that combines Python functions, classes, sensor readings, and alert processing.

## 2. Code and Workflow

The project integrates:
- Sensor classes and objects.
- Sensor reading generation.
- Reading processing and alert detection.
- Security, safety, and comfort alerts.
- A main simulation loop.

## 3. Test Run

**Input:**
```python
run_simulation(duration_minutes=3, system_mode="AWAY")
```

**Evidence produced:**

The simulator successfully ran and displayed:
- Motion detection in the living room.
- Front door security alerts.
- Abnormal kitchen temperature readings.
- Critical smoke alerts in the bedroom.
- Notifications sent to the homeowner.

## 4. Final Output

The simulation completed successfully and displayed formatted sensor readings and alerts.

## 5. Failure or Limitation

During development, an error occurred because `process_reading()` returned `None` instead of an iterable list of alerts. The issue was investigated and corrected.

The notebook output may be truncated by VS Code when the simulation produces a large amount of text.

## 6. Conclusion

The HomeGuard simulator integrates the main components and successfully demonstrates sensor monitoring and alert generation.