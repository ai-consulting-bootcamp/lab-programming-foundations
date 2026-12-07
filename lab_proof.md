# Lab M1.01 – Programming Foundation Exercises

## HomeGuard Security System Simulator

**Author:** Isata Dionne Koroma  
**Course:** AI Consulting & Integration  
**Module:** Week 1  
**Date:** 7 December 2026

## 1. Lab Goal and Artifact

The goal of this lab was to develop a smart home monitoring simulator using Python programming fundamentals.

The system processes temperature, motion, door and smoke sensor readings and generates security, safety and comfort alerts.

**Project file:** [homeguard_system.ipynb](./homeguard_system.ipynb)

**Development environment:** VS Code, Jupyter Notebook and Python 3.11.13.

## 2. Input, Execution and Evidence

I executed the simulator using the AWAY system mode and three monitoring cycles.

Command: `run_simulation(3)`

During one simulation run, the system processed 12 sensor readings from four active sensors.

The recorded evidence included:

- Total alerts: 6
- Recorded events: 18
- LOW alerts: 0
- MEDIUM alerts: 0
- HIGH alerts: 2
- CRITICAL alerts: 4

The simulation output varies because the sensor readings are randomly generated.

## 3. Final Output

The system successfully generated sensor readings, evaluated conditions, triggered alerts and recorded events.

| Test scenario     | Result                             |
| ----------------- | ---------------------------------- |
| Security test     | 2 HIGH alerts and 1 CRITICAL alert |
| Safety test       | 2 CRITICAL alerts                  |
| Comfort test      | 1 LOW alert                        |
| Normal conditions | 0 alerts                           |

The notebook was executed again after restarting the Python kernel. The final normal-conditions test produced four normal sensor readings and zero alerts.

## 4. Failure and Limitations

During the initial security test, an unexpected smoke alert appeared because the smoke sensor retained its value from the previous simulation.

I corrected this issue by resetting all sensor objects before executing the test.

The corrected security test produced three alerts instead of four.

A remaining limitation is that the door-opening duration is randomly simulated rather than measured using actual elapsed time. The simulator also uses a fixed number of monitoring cycles instead of continuous monitoring.

## 5. Reusable Rule for Future Labs

Always reset variables, objects and system states before independent tests to prevent previous results from affecting new tests.

Test individual functions before integrating them into a complete system.

Restart the kernel and run the entire notebook before submission to verify reproducibility.
