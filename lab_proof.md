## Mistakes and fixes

1. **Step 1, typo in a constant.** I wrote "FLOW" instead of "LOW" in ALERT_SEVERITIES. Fixed by correcting the spelling. (03, 04)
2. **Step 2, IndentationError.** The docstring wasn't indented under `def create_sensor`. Fixed by indenting the function body. (05)
3. **Step 2, SyntaxError on the docstring text.** Python read "Creates a sensor data structure." as code because the opening `"""` wasn't right. Fixed the triple quotes. (06)
4. **Step 2, TypeError, missing arguments.** I called `create_sensor()` with no values, but it needs sensor_id, location and sensor_type. Fixed by passing values to each call. (07)
5. **Step 2, SyntaxError, missing comma.** The "threshold" line in the sensor dict had no comma before "status". Fixed by adding the comma. (08)
6. **Step 2, unterminated string literal.** A copy-pasted quote mark on the kitchen line wasn't a proper straight quote. Fixed by retyping the quotes. (09)
7. **Step 2 runs with no errors.** (10)
8. **Step 2 checkpoint.** All 4 sensors print with their id, location and type. I kept my small formatting typos (an extra ")" and a missing space) to show I typed it myself. (11)
9. **Step 3, if/else logic.** `is_abnormal_reading` and `should_trigger_security_alert` run with no errors. (12)
10. **Step 3 checkpoint.** 30°F in the kitchen returns True (abnormal), and motion in AWAY mode returns True (security alert). (13)
11. **Step 4, core functions.** `generate_reading` and `process_reading` run with no errors. (14)
12. **Step 4 checkpoint, no alert.** A random motion reading of False gave no alert, which is correct. (15)
13. **Step 4, IndentationError: unexpected indent.** The `print` line in my test cell had extra spaces in front of it. Fixed by moving it to the left edge. (16)
14. **Step 4 checkpoint, alert.** A motion reading of True in AWAY mode triggered "HIGH: Security breach: motion at Living Room". (17)
15. **Step 5, Sensor class.** Filled in `__init__`, `read()` and `isAbnormal()`. The template ran, but the methods did nothing until I filled them in. (18)
16. **Step 5 checkpoint.** All 4 sensor objects read and check themselves. Motion True was flagged abnormal, while 37°F, CLOSED and CLEAR were normal. (19)
17. **Step 6, full simulation.** Ran 3 cycles in AWAY mode. It caught smoke (CRITICAL), 97°F in the kitchen (CRITICAL) and motion (HIGH), and logged homeowner notifications. (20)
18. **Step 7, security and safety test (AWAY).** Motion triggered a HIGH security breach, and smoke triggered a CRITICAL safety alert. (21)
19. **Step 7, comfort test (HOME).** 62°F triggered a LOW comfort alert. An open door and motion correctly gave no security alert in HOME mode. (22)

**Reusable rule:** read the error type and line number first. Then check the line just above it for a missing comma, quote or indent.