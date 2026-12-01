# Lab Proof - Programming Foundation Exercises

**Author:** Ha Son Phuong  
**Project:** HomeGuard Security System Simulator

## 1. Lab Goal and Artifact

The goal of this lab was to build a smart home security simulator that generates sensor readings, detects abnormal conditions and triggers alerts.

I worked on [homeguard_system.ipynb](./homeguard_system.ipynb) using dictionaries, conditional statements, functions, classes and loops.

## 2. Input and Evidence

I tested the `Sensor` class by creating a temperature sensor called `TEST_001` with a threshold of 35°F and calling `test_sensor.read()`.

The generated reading was 57°F. The `isAbnormal()` method returned `False` because the reading was within the safety range of 35–95°F.

![Screenshot 1 - Sensor test and result](./screenshot_1.png)

## 3. Final Output

I ran the HomeGuard simulation in `AWAY` mode. The system generated readings from all four sensors and displayed HIGH security alerts for an open door and detected motion, as well as CRITICAL safety alerts for detected smoke.

The system also displayed notification log messages and finished with `Simulation complete!`.

![Screenshot 2 - Final simulation output](./screenshot_2.png)

## 4. Failure and Solution

During Step 3, I received an `IndentationError: unexpected indent` in the `should_trigger_security_alert()` function.

The `if system_mode == "AWAY":` statement had an extra space at the beginning. I fixed the error by correcting the indentation and aligning it with the previous statement.

![Screenshot 3 - Indentation error](./screenshot_3.png)

## 5. Reusable Rule

In my next lab, I will make sure that statements belonging to the same code block have consistent indentation. I will use four spaces for each indentation level and test each section before moving on.
