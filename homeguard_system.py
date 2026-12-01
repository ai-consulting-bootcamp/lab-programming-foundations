"""
HomeGuard Security System Simulator
Author: Mohamed Elebiary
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

# Comfort range for HOME mode (learning mode can adjust these)
COMFORT_MIN = 65
COMFORT_MAX = 75


def create_sensor(sensor_id, location, sensor_type, threshold=None):
    """Creates a sensor data structure (a dictionary)."""
    sensor = {
        "id": sensor_id,
        "location": location,
        "type": sensor_type,
        "threshold": threshold,
        "current_value": None,
    }
    return sensor


def create_alert(severity, message, sensor_id, timestamp):
    """Creates an alert data structure (a dictionary)."""
    alert = {
        "severity": severity,
        "message": message,
        "sensor_id": sensor_id,
        "timestamp": timestamp,
    }
    return alert


# Initialize sensors for the Peterson home
sensors = [
    create_sensor("MOTION_001", "Living Room", "motion"),
    create_sensor("TEMP_001", "Kitchen", "temperature", threshold=35),
    create_sensor("DOOR_001", "Front Door", "door"),
    create_sensor("SMOKE_001", "Bedroom", "smoke"),
]


def is_abnormal_reading(sensor, reading_value):
    """Returns True if the reading is abnormal for this sensor type."""
    sensor_type = sensor["type"]

    if sensor_type == "temperature":
        return reading_value < 35 or reading_value > 95
    elif sensor_type == "motion":
        return reading_value == True
    elif sensor_type == "door":
        return reading_value == "OPEN"
    elif sensor_type == "smoke":
        return reading_value == "DETECTED"
    else:
        return False


def should_trigger_security_alert(sensor, reading_value, system_mode):
    """Returns True if a security alert is needed (only in AWAY mode)."""
    # Security alerts only happen when nobody is home
    if system_mode != "AWAY":
        return False

    # Only motion and door sensors count as security sensors
    if sensor["type"] == "motion" or sensor["type"] == "door":
        return is_abnormal_reading(sensor, reading_value)

    return False


def generate_reading(sensor):
    """Generates a random, realistic reading based on the sensor type."""
    sensor_type = sensor["type"]

    if sensor_type == "temperature":
        return random.randint(30, 100)
    elif sensor_type == "motion":
        return random.choice([True, False])
    elif sensor_type == "door":
        return random.choice(["OPEN", "CLOSED"])
    elif sensor_type == "smoke":
        return random.choice(["CLEAR", "DETECTED"])


def process_reading(sensor, reading_value, system_mode):
    """Checks a reading and returns a list of alerts (empty if none)."""
    alerts = []
    timestamp = datetime.now().strftime("%H:%M:%S")

    # Security alerts
    if should_trigger_security_alert(sensor, reading_value, system_mode):
        message = f"SECURITY: {sensor['location']} {sensor['type']} triggered while in {system_mode} mode!"
        alerts.append(create_alert("HIGH", message, sensor["id"], timestamp))

    # Safety alerts
    if sensor["type"] == "temperature":
        if reading_value < 35:
            message = f"SAFETY: {sensor['location']} is {reading_value}°F, frozen pipe risk!"
            alerts.append(create_alert("CRITICAL", message, sensor["id"], timestamp))
        elif reading_value > 95:
            message = f"SAFETY: {sensor['location']} is {reading_value}°F, equipment failure risk!"
            alerts.append(create_alert("HIGH", message, sensor["id"], timestamp))
    elif sensor["type"] == "smoke" and reading_value == "DETECTED":
        message = f"SAFETY: Smoke detected in {sensor['location']}, fire risk!"
        alerts.append(create_alert("CRITICAL", message, sensor["id"], timestamp))

    # Comfort notifications (only in HOME mode)
    if system_mode == "HOME" and sensor["type"] == "temperature":
        if reading_value < COMFORT_MIN or reading_value > COMFORT_MAX:
            message = f"COMFORT: {sensor['location']} is {reading_value}°F, outside the comfort range ({COMFORT_MIN}-{COMFORT_MAX}°F)"
            alerts.append(create_alert("LOW", message, sensor["id"], timestamp))

    return alerts


def trigger_alert(alert):
    """Displays an alert to the user."""
    severity_symbol = {
        "LOW": "ℹ️",
        "MEDIUM": "⚠️",
        "HIGH": "🚨",
        "CRITICAL": "🔥",
    }

    symbol = severity_symbol.get(alert["severity"], "⚠️")
    print(f"[ALERT!] {symbol} {alert['severity']}: {alert['message']}")


def log_event(message, timestamp=None):
    """Logs an event to the console."""
    if timestamp is None:
        timestamp = datetime.now().strftime("%H:%M:%S")
    print(f"[LOG] [{timestamp}] {message}")


# ---------- Checkpoints (tests) ----------
print(f"Initialized {len(sensors)} sensors")
for sensor in sensors:
    print(f"  - {sensor['id']}: {sensor['location']} ({sensor['type']})")

test_sensor = create_sensor("TEMP_TEST", "Test Room", "temperature", threshold=35)
print(f"34°F is abnormal: {is_abnormal_reading(test_sensor, 34)}")
print(f"68°F is abnormal: {is_abnormal_reading(test_sensor, 68)}")

motion_sensor = create_sensor("MOTION_TEST", "Test Room", "motion")
print(f"Motion in AWAY mode triggers alert: {should_trigger_security_alert(motion_sensor, True, 'AWAY')}")
print(f"Motion in HOME mode triggers alert: {should_trigger_security_alert(motion_sensor, True, 'HOME')}")

alerts = process_reading(sensors[0], True, "AWAY")
if alerts:
    trigger_alert(alerts[0])
    log_event("Sending notification to homeowner...")
class Sensor:
    """Represents a sensor in the HomeGuard system."""

    def __init__(self, sensor_id, location, sensor_type, threshold=None):
        self.id = sensor_id
        self.location = location
        self.type = sensor_type
        self.threshold = threshold
        self.current_value = None

    def read(self):
        """Generates and stores a new reading for this sensor."""
        self.current_value = generate_reading({"type": self.type})
        return self.current_value

    def isAbnormal(self):
        """Returns True if the current reading is abnormal."""
        return is_abnormal_reading({"type": self.type}, self.current_value)

    def reset(self):
        """Resets the sensor's current reading to None."""
        self.current_value = None

    def __str__(self):
        """Returns a readable description of the sensor."""
        status = "No reading" if self.current_value is None else str(self.current_value)
        return f"{self.id} ({self.location}): {status}"
def format_reading(sensor, reading):
    """Formats one sensor reading like the lab's sample output."""
    if sensor.type == "motion":
        text = "Activity detected" if reading else "No activity"
        return f"[READING] {sensor.location} Motion: {text}"
    if sensor.type == "door":
        text = "OPENED" if reading == "OPEN" else "CLOSED"
        return f"[READING] {sensor.location}: {text}"
    if sensor.type == "temperature":
        status = "Abnormal" if sensor.isAbnormal() else "Normal"
        return f"[READING] {sensor.location} Temperature: {reading}°F ({status})"
    return f"[READING] {sensor.location} Smoke: {reading}"

def print_daily_summary(alerts):
    """Prints a summary report of all alerts from a simulation run."""
    print("\n=== Daily Summary Report ===")

    if len(alerts) == 0:
        print("No alerts were triggered.")
        return

    # Count alerts per severity and per sensor
    severity_counts = {}
    sensor_counts = {}
    for alert in alerts:
        severity_counts[alert["severity"]] = severity_counts.get(alert["severity"], 0) + 1
        sensor_counts[alert["sensor_id"]] = sensor_counts.get(alert["sensor_id"], 0) + 1

    print("Alerts by severity:")
    for severity in ALERT_SEVERITIES:
        print(f"  {severity}: {severity_counts.get(severity, 0)}")

    most_active = max(sensor_counts, key=sensor_counts.get)
    print(f"Most active sensor: {most_active} ({sensor_counts[most_active]} alerts)")

    print(f"Time range: {alerts[0]['timestamp']} to {alerts[-1]['timestamp']}")

    print("Recommendations:")
    if severity_counts.get("CRITICAL", 0) > 0:
        print("  - Critical alerts occurred: check smoke detectors and temperature control.")
    if severity_counts.get("HIGH", 0) > 0:
        print("  - High alerts occurred: review security and equipment.")
    if severity_counts.get("LOW", 0) > 0:
        print("  - Comfort alerts occurred: adjust the thermostat.")
def run_simulation(duration_minutes, system_mode, learning_mode=False):
    """Runs the HomeGuard simulation for a number of simulated minutes."""
    global COMFORT_MIN, COMFORT_MAX                     
    COMFORT_MIN, COMFORT_MAX = 65, 75                   
    temperature_history = []

    print("\n=== HomeGuard Security System ===")
    print(f"Mode: {system_mode}")

    sensor_objects = [
        Sensor("MOTION_001", "Living Room", "motion"),
        Sensor("MOTION_002", "Hallway", "motion"),                    
        Sensor("TEMP_001", "Kitchen", "temperature", threshold=35),
        Sensor("TEMP_002", "Bedroom", "temperature", threshold=35), 
        Sensor("DOOR_001", "Front Door", "door"),
        Sensor("SMOKE_001", "Bedroom", "smoke"),
    ]

    total_alerts = 0
    all_alerts = []  # keeps every alert for the summary

    for minute in range(duration_minutes):
        # Simulated clock: starts at 14:30:00 and moves forward one minute per loop
        total_minutes = 14 * 60 + 30 + minute
        clock = f"{total_minutes // 60:02d}:{total_minutes % 60:02d}:00"
        print(f"\nTime: {clock}")

        motion_rooms = []         #
        hot_rooms = []            
        smoke_detected = False    
        minute_alerts = []        

        for sensor in sensor_objects:
            reading = sensor.read()
            if sensor.type == "temperature":
                temperature_history.append(reading)
            print(format_reading(sensor, reading))

            # Remember what happened this minute
            if sensor.type == "motion" and reading:
                motion_rooms.append(sensor.location)
            if sensor.type == "temperature" and reading >= 80:
                hot_rooms.append(sensor.location)
            if sensor.type == "smoke" and reading == "DETECTED":
                smoke_detected = True

            # process_reading expects a dictionary, so convert the object
            sensor_dict = {
                "id": sensor.id,
                "location": sensor.location,
                "type": sensor.type,
                "threshold": sensor.threshold,
            }

            alerts = process_reading(sensor_dict, reading, system_mode)
            for alert in alerts:
                trigger_alert(alert)
                alert["timestamp"] = clock
                minute_alerts.append(alert)

        # Challenge 2: motion in two different rooms while AWAY = possible break-in
        if system_mode == "AWAY" and len(motion_rooms) >= 2:
            rooms = ", ".join(motion_rooms)
            alert = create_alert("CRITICAL",
                                 f"SECURITY: Motion in {len(motion_rooms)} rooms ({rooms}), possible break-in!",
                                 "MOTION_ALL", clock)
            trigger_alert(alert)
            minute_alerts.append(alert)

        # Challenge 4: smoke plus high temperatures in several rooms = fire confirmed
        if smoke_detected and len(hot_rooms) >= 2:
            rooms = ", ".join(hot_rooms)
            alert = create_alert("CRITICAL",
                                 f"SAFETY: Smoke and high temperatures in {rooms}, fire confirmed!",
                                 "SMOKE_ALL", clock)
            trigger_alert(alert)
            minute_alerts.append(alert)

        total_alerts += len(minute_alerts)
        all_alerts.extend(minute_alerts)

        # Learning mode: move the comfort range to the average temperature seen so far
        if learning_mode:                                                                
            average = sum(temperature_history) / len(temperature_history)                
            COMFORT_MIN = round(average - 5)                                             
            COMFORT_MAX = round(average + 5)                                             
            print(f"[LEARNING] Average temperature {average:.1f}°F, comfort range now {COMFORT_MIN}-{COMFORT_MAX}°F")   # NEW

    print_daily_summary(all_alerts)
    print(f"\nSimulation complete. Total alerts: {total_alerts}")
class_sensor = Sensor("TEST_001", "Test Room", "temperature", threshold=35)
class_sensor.read()
print(f"Sensor reading: {class_sensor.current_value}")
print(f"Is abnormal: {class_sensor.isAbnormal()}")
print(f"Sensor info: {class_sensor}")
print("\n##### SCENARIO 1: AWAY mode (security alerts) #####")
run_simulation(10, "AWAY")

print("\n##### SCENARIO 2: SLEEP mode (safety alerts only) #####")
run_simulation(3, "SLEEP")

print("\n##### SCENARIO 3: HOME mode (comfort alerts) #####")
run_simulation(5, "HOME")

print("\n##### BONUS: HOME mode with learning mode #####")
run_simulation(5, "HOME", learning_mode=True)