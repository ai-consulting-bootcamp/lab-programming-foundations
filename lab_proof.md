# Lab Proof: HomeGuard Security System Simulator

**Author:** Edgar
**Assignment:** Smart Home Monitoring System (Steps 1-7)

## 1. Project Overview
This project simulates a smart home security system. It processes sensor readings (motion, temperature, door, smoke) and triggers alerts based on system modes (HOME, AWAY, SLEEP). The code evolved from using basic dictionaries to an Object-Oriented approach using a `Sensor` class.

## 2. Implementation Summary
- **Step 1 & 2:** Created the initial system state, sensor dictionaries, and alert structures.
- **Step 3:** Implemented logic to detect abnormal readings and determine if security alerts should trigger.
- **Step 4:** Built functions to generate realistic random readings and process them to append alerts to a list.
- **Step 5:** Refactored the sensor dictionaries into a `Sensor` class with `read()`, `isAbnormal()`, and `reset()` methods.
- **Step 6 & 7:** Created a `run_simulation()` loop that ties everything together, simulating time passing, reading sensors, displaying formatted output, and triggering alerts.

## 3. Test Scenarios & Proof of Execution

Below are the proofs of execution for the required test scenarios from Step 7.

### Scenario A: Security Test (`system_mode="AWAY"`)
**Objective:** Verify that the system handles security and safety alerts when armed (AWAY mode). Note: The random generator produced a CRITICAL temperature alert during this specific run.

**Proof of Execution:**
![Teste do modo AWAY](teste_away.png)

---

### Scenario B: Comfort Test (`system_mode="HOME"`)
**Objective:** Verify that temperature sensors trigger MEDIUM comfort alerts when out of the 68-75°F range, and that safety alerts (like smoke) still work.

**Proof of Execution:**
![Teste do modo HOME](teste_home.png)

---

### Scenario C: Sleep Mode Test (`system_mode="SLEEP"`)
**Objective:** Verify that smoke and extreme safety alerts still trigger correctly in SLEEP mode, while motion does not trigger a security panic.

**Proof of Execution:**
![Teste do modo SLEEP](teste_sleep.png)

## 4. Conclusion
The HomeGuard simulator successfully reads simulated sensor data, evaluates it against safety and security thresholds, and outputs formatted alerts. The refactoring into a `Sensor` class in Step 5 made the main simulation loop cleaner and easier to manage.