### Lab proof

## Run command

```bash
jupyter notebook homeguard_system.ipynb


## Program Output
Screnshot 1: is proof I didn't understand a thing... so I copied the code provided at the checkpoint.
Screenshot 2: once I run the copied code, it gave me this message. Which means that the error happened because my print code at the bottom uses the keys 'id' and 'type'. I previously named those keys "sensor_id" and "sensor_type", so Python can't find 'id'. So i will change the keys.
Screenshot 3: returned an small indentation error, I corrected it.
Screenshot 4: checkpoint for step 3, had an error: "Motion in AWAY mode triggers alert: False' , when it should be TRUE. Why: return makes Python stop the function. The old else: return False answered "no alert" for every sensor that wasn't smoke or temperature, so Python never got to the motion and door checks. Deleting it lets those sensors reach their own checks.
Screenshot 5: checkpoint for step 5 failed. It had 2 errors to fix: The alerts are text, but trigger_alert expects dictionaries, and the security check ignores the reading (raises an alert whenever the system is AWAY, even if there's no motion (False) or the door is "CLOSED". It also skips the rule that an open door during SLEEP is an alert. The should_trigger_security_alert already handles all of this, so call it instead.)
Screenshot 6: The error means process_reading gave back nothing (None) instead of a list of alerts. So somewhere, process_reading isn't reaching return alerts. The return alerts line was missing at the end of process_reading.
Screenshot 7: example of the final output.


## Final Output
==================================================
=== HomeGuard Security System ===
==================================================
Mode: AWAY


Time: 19:49:28
[READING] Living Room Motion: No activity
[READING] Kitchen Temperature: 31°F (Abnormal)
[ALERT!] 🚨 HIGH: Safety: temperature at Kitchen (31)
[LOG] [19:49:28] Sending notification to homeowner...
[READING] Front Door: CLOSED
[READING] Bedroom Smoke: DETECTED
[ALERT!] 🔥 CRITICAL: Safety: smoke at Bedroom (DETECTED)
[LOG] [19:49:28] Sending notification to homeowner...

Time: 19:49:29
[READING] Living Room Motion: No activity
[READING] Kitchen Temperature: 43°F (Abnormal)
[READING] Front Door: CLOSED
[READING] Bedroom Smoke: DETECTED
[ALERT!] 🔥 CRITICAL: Safety: smoke at Bedroom (DETECTED)
[LOG] [19:49:29] Sending notification to homeowner...

Time: 19:49:29
...

==================================================
Simulation complete!
==================================================
Output is truncated. View as a scrollable element or open in a text editor. Adjust cell output settings...

==================================================
=== HomeGuard Security System ===
==================================================
Mode: AWAY


Time: 20:23:23
[READING] Living Room Motion: No activity
[READING] Kitchen Temperature: 31°F (Abnormal)
[ALERT!] 🚨 HIGH: Safety: temperature at Kitchen (31)
[LOG] [20:23:23] Sending notification to homeowner...
[READING] Front Door: CLOSED
[READING] Bedroom Smoke: DETECTED
[ALERT!] 🔥 CRITICAL: Safety: smoke at Bedroom (DETECTED)
[LOG] [20:23:23] Sending notification to homeowner...

Time: 20:23:23
[READING] Living Room Motion: No activity
[READING] Kitchen Temperature: 52°F (Abnormal)
[READING] Front Door: CLOSED
[READING] Bedroom Smoke: CLEAR

Time: 20:23:24
[READING] Living Room Motion: DETECTED
[ALERT!] 🚨 HIGH: Security: motion at Living Room (True)
...

==================================================
Simulation complete!
==================================================
Output is truncated. View as a scrollable element or open in a text editor. Adjust cell output settings...


==================================================
=== HomeGuard Security System ===
==================================================
Mode: AWAY


Time: 20:24:11
[READING] Living Room Motion: DETECTED
[ALERT!] 🚨 HIGH: Security: motion at Living Room (True)
[LOG] [20:24:11] Sending notification to homeowner...
[READING] Kitchen Temperature: 45°F (Abnormal)
[READING] Front Door: OPEN
[ALERT!] 🚨 HIGH: Security: door at Front Door (OPEN)
[LOG] [20:24:11] Sending notification to homeowner...
[READING] Bedroom Smoke: DETECTED
[ALERT!] 🔥 CRITICAL: Safety: smoke at Bedroom (DETECTED)
[LOG] [20:24:11] Sending notification to homeowner...

Time: 20:24:11
[READING] Living Room Motion: No activity
[READING] Kitchen Temperature: 70°F (Normal)
[READING] Front Door: OPEN
[ALERT!] 🚨 HIGH: Security: door at Front Door (OPEN)
[LOG] [20:24:11] Sending notification to homeowner...
[READING] Bedroom Smoke: CLEAR
...

==================================================
Simulation complete!
==================================================
Output is truncated. View as a scrollable element or open in a text editor. Adjust cell output settings...======
Output is truncated. View as a scrollable element or open in a text editor. Adjust cell output settings...