# Programming Foundation Exercises

> **How you'll submit this lab**
>
> This repo is your lab. Fork it, do the work described below in your fork, then open a pull
> request back into this repository. An AI reviewer will check your PR against `rubric.md` and
> leave feedback directly on the PR. See `README.md` for the full workflow.

**Scenario**  
You've been hired by a startup company called HomeGuard to develop a prototype for their smart home monitoring system. The system uses various sensors throughout a house to detect potential security issues, comfort problems, and equipment failures. Your job is to create a simulator that processes sensor readings and triggers appropriate alerts.

**Learning Objectives**
- [ ] Implement conditional logic using if/else statements to check sensor thresholds and system modes
- [ ] Create and use data structures (dictionaries) to represent sensors, alerts, and system state
- [ ] Write functions to process sensor data, generate readings, and trigger alerts
- [ ] Design and implement a Sensor class with properties and methods
- [ ] Integrate all components to build a complete security system simulator

**Estimated Time:** 90-120 minutes

**Prerequisites:**
- [ ] Basic understanding of Python syntax
- [ ] Familiarity with variables and data types
- [ ] Knowledge of how to run Python scripts

---

## Core path

1. Create one sensor dictionary.
2. Create one alert dictionary.
3. Write the abnormal-reading checks.
4. Generate and process readings.
5. Create the `Sensor` class.
6. Connect the components and test three scenarios.

> **Work requirement:** The tips provide guidance and partial templates. They do not provide the complete solution. You must write, run, test, and explain your own code.

## Introduction

Welcome to the HomeGuard Security System lab! In this exercise, you'll build a complete simulator for a smart home monitoring system. This lab will help you practice fundamental programming concepts that are essential for AI and software development.

**Why this matters:**
This lab simulates how AI systems preprocess real-world sensor data, make decisions based on thresholds, and trigger appropriate responses. These patterns are used extensively in IoT devices, robotics, and automated systems.

**Success criteria:**
- [ ] Your code runs without errors
- [ ] All sensors can be read and processed
- [ ] Alerts are triggered correctly based on conditions
- [ ] The simulator displays formatted output matching the sample
- [ ] Your code includes proper comments explaining each section

---

## Background Story

HomeGuard's client, the Peterson family, wants to monitor their vacation home while they're away. They've installed:

- **Motion sensors** in each room to detect intruders
- **Temperature sensors** to prevent frozen pipes or fire hazards
- **Door sensors** to track entry points
- **Smoke detectors** for fire safety

Your simulator needs to:
- Generate realistic sensor readings
- Detect abnormal conditions
- Trigger appropriate alerts
- Log all events for review

---

## System Requirements

The simulator must handle these scenarios:

**Security Alerts:**
- Motion detected when house is in "away" mode
- Door opened when house is in "away" mode
- Multiple sensors triggered simultaneously (possible break-in)

**Safety Alerts:**
- Temperature below 35°F (frozen pipe risk)
- Temperature above 95°F (equipment failure)
- Smoke detected (fire risk)

**Comfort Notifications:**
- Temperature outside comfort range (65-75°F) when home is in "home" mode
- Unusual patterns (like a door left open for >5 minutes)

---

## Step-by-Step Instructions

### Step 1: Setting Up the Project

**Objective:** Create your project file and set up the basic structure.

**What to do:**
1. Create a new Python file named `homeguard_system.ipynb`
2. Add a header comment with your name and the project description
3. Import the necessary modules (`random` for generating sensor readings and `datetime` for timestamps)

**Code template:**
<details>
<summary>Show code for this step (python)</summary>

```python
"""
HomeGuard Security System Simulator
Author: [Your Name]
Description: A smart home monitoring system that processes sensor readings
             and triggers alerts for security, safety, and comfort issues.
"""

import random
from datetime import datetime

# System configuration
HOME_MODES = ["HOME", "AWAY", "SLEEP"]
ALERT_SEVERITIES = ["LOW", "MEDIUM", "HIGH", "CRITICAL"]

# Current system state
current_mode = "AWAY"
```

</details>

**Expected outcome:** You should have a Python file that runs without errors (though it won't do anything yet).

**Checkpoint:** Run your file with `python homeguard_system.py`. It should execute without errors.

---

### Step 2: Creating Data Structures

**Objective:** Define the data structures (dictionaries) that will represent sensors, alerts, and system state.

**What to do:**
1. Create a function that initializes sensor data structures
2. Define the structure for storing sensor information
3. Define the structure for storing alert information

**Explanation:** In Python, we use dictionaries to represent structured data. A dictionary is like a container that stores key-value pairs. For example, a sensor might have an "id", "location", "type", and "current_value".

**Code template:**
<details>
<summary>Show code for this step (python)</summary>

```python
def create_sensor(sensor_id, location, sensor_type, threshold=None):
    """
    Creates a sensor data structure.
    
    Parameters:
    - sensor_id: Unique identifier for the sensor
    - location: Where the sensor is located (e.g., "Living Room")
    - sensor_type: Type of sensor ("motion", "temperature", "door", "smoke")
    - threshold: Optional threshold value for the sensor
    
    Returns:
    - A dictionary representing the sensor
    """
    sensor = {
    }
    return sensor

def create_alert(severity, message, sensor_id, timestamp):
    """
    Creates an alert data structure.
    
    Parameters:
    - severity: Alert severity level (LOW, MEDIUM, HIGH, CRITICAL)
    - message: Description of the alert
    - sensor_id: ID of the sensor that triggered the alert
    - timestamp: When the alert was triggered
    
    Returns:
    - A dictionary representing the alert
    """
    alert = {
    }
    return alert

# Initialize sensors for the Peterson home
sensors = [
    create_sensor(), #motion for the living room 
    create_sensor(), #temperature for the kitchen with threshold
    create_sensor(), #door for the front door
    create_sensor()  #smoke for the bedroom 
]
```

</details>

**Expected outcome:** You now have functions to create sensor and alert structures, and a list of sensors initialized.

**Checkpoint:** Add a test print statement to verify your sensors are created:

<details>
<summary>Show code for this step (python)</summary>

```python
print(f"Initialized {len(sensors)} sensors")
for sensor in sensors:
    print(f"  - {sensor['id']}: {sensor['location']} ({sensor['type']})")
```

</details>

---

### Step 3: Implementing If/Else Logic

**Objective:** Write conditional statements to check sensor thresholds and system modes.

**What to do:**
1. Create a function that checks if a sensor reading is abnormal
2. Use if/else statements to compare values against thresholds
3. Check the system mode to determine if alerts should be triggered

**Explanation:** If/else statements allow your program to make decisions. For example, "IF the temperature is below 35°F, THEN trigger a critical alert."

**Code template:**
<details>
<summary>Show code for this step (python)</summary>

```python

def is_abnormal_reading(sensor, reading_value):
    """
    Checks if a sensor reading is abnormal based on sensor type and thresholds.
    
    Parameters:
    - sensor: Sensor dictionary
    - reading_value: The current reading from the sensor
    
    Returns:
    - True if the reading is abnormal, False otherwise
    """
    sensor_type = sensor["type"]
    
    # YOUR CODE HERE: Add if/else logic to check for abnormal readings
    # For temperature sensors: check if below 35°F or above 95°F
    # For motion sensors: check if motion is detected (reading_value == True)
    # For door sensors: check if door is open (reading_value == "OPEN")
    # For smoke sensors: check if smoke is detected (reading_value == "DETECTED")
    


def should_trigger_security_alert(sensor, reading_value, system_mode):
    """
    Determines if a security alert should be triggered.
    
    Parameters:
    - sensor: Sensor dictionary
    - reading_value: The current reading from the sensor
    - system_mode: Current system mode (HOME, AWAY, SLEEP)
    
    Returns:
    - True if a security alert should be triggered, False otherwise
    """
 
```

</details>

**Expected outcome:** You have functions that use if/else statements to make decisions about sensor readings.

**Checkpoint:** Test your functions:
<details>
<summary>Show code for this step (python)</summary>

```python
# Test temperature check
test_sensor = create_sensor("TEMP_TEST", "Test Room", "temperature", threshold=35)
print(f"34°F is abnormal: {is_abnormal_reading(test_sensor, 34)}")  # Should be True
print(f"68°F is abnormal: {is_abnormal_reading(test_sensor, 68)}")  # Should be False

# Test security alert
motion_sensor = create_sensor("MOTION_TEST", "Test Room", "motion")
print(f"Motion in AWAY mode triggers alert: {should_trigger_security_alert(motion_sensor, True, 'AWAY')}")  # Should be True
print(f"Motion in HOME mode triggers alert: {should_trigger_security_alert(motion_sensor, True, 'HOME')}")  # Should be False
```

</details>

---

### Step 4: Building Functions

**Objective:** Create functions to generate sensor readings, process them, trigger alerts, and log events.

**What to do:**
1. Write a function to generate realistic sensor readings
2. Create a function to process readings and determine if alerts are needed
3. Implement a function to trigger and display alerts
4. Add a logging function to record all events

**Explanation:** Functions are reusable blocks of code that perform specific tasks. They help organize your code and make it easier to maintain.

**Code template:**
<details>
<summary>Show code for this step (python)</summary>

```python
def generate_reading(sensor):
    """
    Generates a realistic reading for a sensor.
    
    Parameters:
    - sensor: Sensor dictionary
    
    Returns:
    - A realistic reading value based on sensor type
    """    
    # YOUR CODE HERE: Generate appropriate readings based on sensor type
    # Use random values to simulate real sensor data
    # - Temperature: random value between 30-100°F
    # - Motion: random boolean (True/False)
    # - Door: random choice between "OPEN" and "CLOSED"
    # - Smoke: random choice between "CLEAR" and "DETECTED"


def process_reading(sensor, reading_value, system_mode):
    """
    Processes a sensor reading and determines if alerts are needed.
    
    Parameters:
    - sensor: Sensor dictionary
    - reading_value: The reading from the sensor
    - system_mode: Current system mode
    
    Returns:
    - A list of alerts (empty if no alerts needed)
    """
    alerts = []
    timestamp = datetime.now().strftime("%H:%M:%S")
    
    # YOUR CODE HERE: Check for different types of alerts
    # 1. Check for security alerts (motion/door in AWAY mode)
    # 2. Check for safety alerts (temperature extremes, smoke)
    # 3. Check for comfort notifications (temperature out of range in HOME mode)
    
    # Security alerts
  

    # Safety alerts
    
    
    # Comfort notifications (only in HOME mode)
    pass 

# Feel free to change the function signatures or add helper functions as needed, these are just some suggestions to make the code more friendly! 
def trigger_alert(alert):
    """
    Displays an alert to the user.
    
    Parameters:
    - alert: Alert dictionary
    """
    severity_symbol = {
        "LOW": "ℹ️",
        "MEDIUM": "⚠️",
        "HIGH": "🚨",
        "CRITICAL": "🔥"
    }
    
    symbol = severity_symbol.get(alert["severity"], "⚠️")
    print(f"[ALERT!] {symbol} {alert['severity']}: {alert['message']}")

def log_event(message, timestamp=None):
    """
    Logs an event to the console.
    
    Parameters:
    - message: The message to log
    - timestamp: Optional timestamp (uses current time if not provided)
    """
    if timestamp is None:
        timestamp = datetime.now().strftime("%H:%M:%S")
    print(f"[LOG] [{timestamp}] {message}")
```

</details>

**Expected outcome:** You have all the core functions needed to process sensor data and trigger alerts.

**Checkpoint:** Test your functions:
<details>
<summary>Show code for this step (python)</summary>

```python
# Test reading generation
test_sensor = sensors[0]  # Motion sensor
reading = generate_reading(test_sensor)
print(f"Generated reading for {test_sensor['location']}: {reading}")

# Test processing
alerts = process_reading(test_sensor, True, "AWAY")
if alerts:
    trigger_alert(alerts[0])
```

</details>

---

### Step 5: Creating Classes

**Objective:** Convert the sensor dictionary into a Sensor class with methods.

**What to do:**
1. Define a Sensor class with an `__init__` method
2. Add methods: `read()`, `isAbnormal()`, and `reset()`
3. Update your code to use the Sensor class instead of dictionaries

**Explanation:** Classes are blueprints for creating objects. They combine data (properties) and functions (methods) into a single unit. This makes your code more organized and easier to work with.

**Code template:**
<details>
<summary>Show code for this step (python)</summary>

```python
class Sensor:
    """
    Represents a sensor in the HomeGuard system.
    """
    
    def __init__(self, sensor_id, location, sensor_type, threshold=None):
        """
        Initializes a new sensor.
        
        Parameters:
        - sensor_id: Unique identifier for the sensor
        - location: Where the sensor is located
        - sensor_type: Type of sensor ("motion", "temperature", "door", "smoke")
        - threshold: Optional threshold value for the sensor
        """

    
    def read(self):
        """
        Generates and stores a new reading for this sensor.
        
        Returns:
        - The reading value
        """
        # YOUR CODE HERE: Generate a reading and store it in self.current_value
        
    def isAbnormal(self):
        """
        Checks if the current reading is abnormal.
        
        Returns:
        - True if the reading is abnormal, False otherwise
        """
        # YOUR CODE HERE: Use the is_abnormal_reading function logic
  
    
    def reset(self):
        """
        Resets the sensor's current reading to None.
        """
        # YOUR CODE HERE: Set current_value to None
        self.current_value = None
    
    def __str__(self):
        """
        Returns a string representation of the sensor.
        """
        status = "No reading" if self.current_value is None else str(self.current_value)
        return f"{self.id} ({self.location}): {status}"

# Create sensor objects using the class
sensor_objects = [
    Sensor("MOTION_001", "Living Room", "motion"),
    Sensor("TEMP_001", "Kitchen", "temperature", threshold=35),
    Sensor("DOOR_001", "Front Door", "door"),
    Sensor("SMOKE_001", "Bedroom", "smoke")
]
```

</details>

**Expected outcome:** You have a Sensor class and can create sensor objects.

**Checkpoint:** Test your class:
<details>
<summary>Show code for this step (python)</summary>

```python
# Create and test a sensor
test_sensor = Sensor("TEST_001", "Test Room", "temperature", threshold=35)
test_sensor.read()
print(f"Sensor reading: {test_sensor.current_value}")
print(f"Is abnormal: {test_sensor.isAbnormal()}")
print(f"Sensor info: {test_sensor}")
```

</details>

---

### Step 6: Integrating Everything

**Objective:** Combine all components into a complete simulator that runs continuously.

**What to do:**
1. Create a main simulation loop
2. Integrate all your functions and classes
3. Format the output to match the sample

**Code template:**
<details>
<summary>Show code for this step (python)</summary>

```python
def run_simulation(duration_minutes=5, system_mode="AWAY"):
    """
    Runs the HomeGuard security system simulation.
    
    Parameters:
    - duration_minutes: How long to run the simulation (default: 5 minutes)
    - system_mode: System mode (HOME, AWAY, SLEEP)
    """
    print("=" * 50)
    print("=== HomeGuard Security System ===")
    print("=" * 50)
    print(f"Mode: {system_mode}\n")
    
    # Use sensor objects instead of dictionaries
    sensors = [
        Sensor("MOTION_001", "Living Room", "motion"),
        Sensor("TEMP_001", "Kitchen", "temperature", threshold=35),
        Sensor("DOOR_001", "Front Door", "door"),
        Sensor("SMOKE_001", "Bedroom", "smoke")
    ]
    
    # Simulate time passing (each iteration = 1 minute)
    for minute in range(duration_minutes):
        current_time = datetime.now().strftime("%H:%M:%S")
        print(f"\nTime: {current_time}")
        
        # Read all sensors
        for sensor in sensors:
            reading = sensor.read()
            
            # Display the reading
            if sensor.type == "temperature":
                status = "Normal" if 65 <= reading <= 75 else "Abnormal"
                print(f"[READING] {sensor.location} Temperature: {reading}°F ({status})")
            elif sensor.type == "motion":
                status = "DETECTED" if reading else "No activity"
                print(f"[READING] {sensor.location} Motion: {status}")
            elif sensor.type == "door":
                print(f"[READING] {sensor.location}: {reading}")
            elif sensor.type == "smoke":
                print(f"[READING] {sensor.location} Smoke: {reading}")
            
            # Process the reading and trigger alerts if needed
            # Convert sensor object to dict format for process_reading function
            sensor_dict = {
                "id": sensor.id,
                "location": sensor.location,
                "type": sensor.type,
                "threshold": sensor.threshold
            }
            alerts = process_reading(sensor_dict, reading, system_mode)
            
            # Trigger all alerts
            for alert in alerts:
                trigger_alert(alert)
                if alert["severity"] in ["HIGH", "CRITICAL"]:
                    log_event("Sending notification to homeowner...")
        
        # Small delay to make output readable (optional)
        import time
        time.sleep(0.5)  # 0.5 second delay between iterations
    
    print("\n" + "=" * 50)
    print("Simulation complete!")
    print("=" * 50)

# Main execution
if __name__ == "__main__":
    # Run the simulation
    run_simulation(duration_minutes=3, system_mode="AWAY")
```

</details>

**Expected outcome:** You have a complete, working simulator that runs and displays formatted output.

**Checkpoint:** Run your complete program and verify it produces output similar to the sample.

---

### Step 7: Testing Your System

**Objective:** Verify your system works correctly and handles all scenarios.

**What to do:**
1. Run your simulator multiple times to see different scenarios
2. Test different system modes (HOME, AWAY, SLEEP)
3. Verify that alerts trigger correctly
4. Check that the output is formatted properly

**Test scenarios:**
1. **Security Test:** Run with `system_mode="AWAY"` and verify security alerts trigger
2. **Safety Test:** Check that temperature and smoke alerts work
3. **Comfort Test:** Run with `system_mode="HOME"` and verify comfort notifications appear

**Expected output format:**
<details>
<summary>Show code for this step (code)</summary>

```
=== HomeGuard Security System ===
Time: 14:30:00
Mode: AWAY

[READING] Living Room Motion: No activity
[READING] Front Door: CLOSED
[READING] Kitchen Temperature: 68°F (Normal)
[READING] Bedroom Smoke: CLEAR

Time: 14:31:00
[READING] Front Door: OPENED
[ALERT!] 🚨 HIGH: SECURITY: Front Door opened while in AWAY mode!
[LOG] [14:31:00] Sending notification to homeowner...
```

</details>

**Checkpoint:** Your simulator should run without errors and display formatted output for all sensor types.

---

## Submission Guidelines

Submit one `lab_proof.md` with the code or workflow export, one run or query with its input, the evidence it produced, the final output, and one failure or limitation you hit.

- Make `lab_proof.md` the entry point for the reviewer.
- Keep supporting files next to it and link them from `lab_proof.md`.

## Troubleshooting

**Common issues and solutions:**

**Issue 1: "NameError: name 'sensor' is not defined"**
- **Solution:** Make sure you've created your sensors list before trying to use it. Check that all variable names are spelled correctly.

**Issue 2: "TypeError: '>' not supported between instances of 'str' and 'int'"**
- **Solution:** This happens when comparing different data types. Make sure you're comparing numbers with numbers (e.g., `reading_value < 35` not `reading_value < "35"`).

**Issue 3: "Alerts not triggering when they should"**
- **Solution:** Check your if/else conditions. Make sure you're checking the correct conditions (e.g., `system_mode == "AWAY"` not `system_mode = "AWAY"`). Remember `==` is for comparison, `=` is for assignment.

**Issue 4: "Random values not generating correctly"**
- **Solution:** Make sure you've imported the `random` module at the top of your file with `import random`.

**Issue 5: "Class methods not working"**
- **Solution:** Make sure your class methods include `self` as the first parameter. Check that you're calling methods on instances (e.g., `sensor.read()`) not on the class itself.

**Issue 6: "Output formatting looks wrong"**
- **Solution:** Check your print statements. Make sure you're using f-strings correctly (e.g., `f"Temperature: {value}°F"`).

---

## Bonus Challenges

If you finish early, try these additional challenges:

### Challenge 1: Learning Mode
Add a "learning mode" that adjusts normal temperature ranges based on historical patterns. Track the average temperature over time and adjust the comfort range accordingly.

### Challenge 2: False-Alarm Detection
Implement a system that requires multiple confirmations before triggering a critical alert. For example, require motion to be detected in two different rooms before triggering a break-in alert.

### Challenge 3: Daily Summary Report
Create a function that generates a daily summary report showing:
- Total number of alerts by severity
- Most active sensor
- Time range of alerts
- Recommendations based on patterns

### Challenge 4: Interconnected Alerts
Add logic so that when smoke is detected, the system automatically checks all temperature sensors. If multiple sensors show high temperatures, increase the alert severity.

---

## Additional Resources

**Reference materials:**
- [Python Dictionaries Documentation](https://docs.python.org/3/tutorial/datastructures.html#dictionaries)
- [Python Classes Tutorial](https://docs.python.org/3/tutorial/classes.html)
- [Python If/Else Statements](https://docs.python.org/3/tutorial/controlflow.html#if-statements)
- [Python Functions Guide](https://docs.python.org/3/tutorial/controlflow.html#defining-functions)

**Tools and software:**
- [Python Official Website](https://www.python.org/)
- [Python IDLE](https://docs.python.org/3/library/idle.html) - Built-in Python editor
- [VS Code](https://code.visualstudio.com/) - Popular code editor with Python support

**Further reading:**
- [Real-World IoT Sensor Applications](https://www.iotforall.com/what-are-iot-sensors)
- [Decision Making in Programming](https://realpython.com/python-conditional-statements/)
- [Object-Oriented Programming Basics](https://realpython.com/python3-object-oriented-programming/)

---

## To-Do List

- [ ] Read and understand the lab requirements
- [ ] Complete Step 1: Setting Up the Project
- [ ] Complete Step 2: Creating Data Structures
- [ ] Complete Step 3: Implementing If/Else Logic
- [ ] Complete Step 4: Building Functions
- [ ] Complete Step 5: Creating Classes
- [ ] Complete Step 6: Integrating Everything
- [ ] Complete Step 7: Testing Your System
- [ ] Test your code with different scenarios
- [ ] Review your code and add comments
- [ ] Submit your work

---

## Learning Reflection

After completing this lab, reflect on what you've learned:

1. **If/Else Logic:** How did you use conditional statements to make decisions in your code?
2. **Data Structures:** What information did you store in dictionaries, and why was this useful?
3. **Functions:** How did breaking your code into functions make it easier to work with?
4. **Classes:** What advantages did using a class provide over just using dictionaries?

**Key takeaways:**
- Conditional logic (if/else) is essential for making decisions in programs
- Data structures help organize related information
- Functions make code reusable and easier to maintain
- Classes combine data and behavior into organized units

These concepts form the foundation of all programming and are especially important for AI systems that need to process data and make decisions.

---

*Good luck with your HomeGuard Security System! Remember to test your code frequently and don't hesitate to ask for help if you get stuck.*

## Progressive tips and templates

Use this section only after you try the core path.

### Tip 1: Check one result at a time

Print one sensor, one reading, and one alert before you connect the full system.

### Tip 2: Keep each function focused

Each function should create one object, check one condition, or process one collection.


## Learning flow and CFU

Use this workflow for the lab.

1. Complete the core path before you start optional work.
2. Work on one step at a time. Use a 20-minute work block.
3. After each block, write one sentence: what changed, what you observed, or what you will check next.
4. If you are stuck for 10 minutes, stop. Record the symptom, two possible causes, and the smallest next check.
5. Use AI for explanation, review, or debugging. Keep the final code, evidence, and decisions in your own files.

### CFU check

Submit `lab_proof.md` with these five items:

- The lab goal and the artifact that you changed.
- One input or run and the evidence that it produced.
- The final output.
- One failure, limitation, or unanswered question.
- One reusable rule for your next lab.

Use short sentences. Name files, commands, inputs, and outputs. This check supports clear technical writing, focused task steps, and structured reflection.
