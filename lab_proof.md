# Lab Proof – HomeGuard Security System Simulator

**Author:** Seema Homkar
**Lab:** M1.01 – Programming Foundation Exercises

## 1. Code
- Notebook: [homeguard_system.ipynb](homeguard_system.ipynb)

The notebook contains, in order:
- Step 1: setup (imports, system modes, severities)
- Step 2: `create_sensor` and `create_alert` dictionaries
- Step 3: `is_abnormal_reading` and `should_trigger_security_alert` (if/else logic)
- Step 4: `generate_reading`, `process_reading`, `trigger_alert`, `log_event`
- Step 5: `Sensor` class with `read()`, `isAbnormal()`, `reset()`, `to_dict()`
- Step 6: `run_simulation()`, which integrates everything, plus break-in detection and door-left-open tracking
- Step 7: test runs in AWAY / HOME / SLEEP mode and forced scenario tests

## 2. Run and input
- **Function called:** `run_simulation(duration_minutes=5, system_mode="AWAY")`
- **Seed:** `random.seed(42)` (so the run can be reproduced)
- **How to reproduce:** open the notebook → Restart Kernel → Run All

## 3. Evidence (output of the run)
```
[PASTE THE OUTPUT OF YOUR SEEDED AWAY RUN HERE]
```

## 4. Final output: test results
| Test | Input | Expected | Result |
|---|---|---|---|
| Security | Door OPEN, AWAY mode | HIGH alert | ✅ [paste alert line] |
| Security | Door OPEN, HOME mode | No alert | ✅ `[]` |
| Safety | Temp 30°F | CRITICAL (frozen pipes) | ✅ |
| Safety | Temp 98°F | HIGH (equipment failure) | ✅ |
| Safety | Smoke DETECTED, SLEEP mode | CRITICAL | ✅ |
| Comfort | Temp 80°F, HOME mode | LOW comfort alert | ✅ |
| Comfort | Temp 80°F, AWAY mode | No alert | ✅ `[]` |
| Break-in | Motion + door in same minute, AWAY | CRITICAL | ✅ |

**Forced test output:**
```
[PASTE THE OUTPUT OF YOUR FORCED-TEST CELL HERE]
```

## 5. Failure / limitation
**Door-left-open alert is hard to trigger with random data.** The door reading is a 50/50
random choice every minute, so the chance of it staying open for 6 minutes in a row is
(1/2)^6 ≈ 1.6%. In normal simulation runs, the ">5 minutes open" notification almost never
appears, even though the logic is implemented. A real system would use actual sensor
data, or the generator could be weighted so doors stay in their last state most of the time.

**Other issues hit:**
- The instructions say to create `homeguard_system.ipynb` but run it with
  `python homeguard_system.py`. I used a Jupyter notebook and ran it with Run All instead.
- The sample output shows `OPENED`, but the generator spec uses `"OPEN"`. I used `"OPEN"`
  everywhere for consistency.
- Random readings made the safety and comfort tests unreliable, so I added forced-input
  tests and used `random.seed()` for reproducible runs.