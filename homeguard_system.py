# =============================================================================
# HomeGuard Security System Simulator
# Author: Simon Deichsel
# Description: Prototype simulator for a smart home monitoring system.
#              Generates sensor readings (motion, door, temperature, smoke),
#              checks them against thresholds and the system mode, and
#              triggers + logs alerts.
# =============================================================================

# --- Step 1: Imports ---------------------------------------------------------
import random                      # to generate random sensor readings
from datetime import datetime, timedelta  # for timestamps


# --- Step 2: Data structures (dictionaries) ----------------------------------
# Sensors started as dictionaries too; in Step 5 they became a Sensor class.
# Alerts and the overall system state stay dictionaries.

def create_alert(severity, category, message, time):
    """Return a dictionary that represents one alert."""
    return {
        "severity": severity,      # "LOW", "MEDIUM", "HIGH", "CRITICAL"
        "category": category,      # "SECURITY", "SAFETY", "COMFORT"
        "message": message,
        "time": time,
    }


# The overall system state is also a dictionary
system_state = {
    "mode": "AWAY",                # "HOME", "AWAY" or "SLEEP"
    "alerts": [],                  # list of alert dictionaries
    "log": [],                     # list of log lines
}


# --- Step 3: If/else logic ---------------------------------------------------

# Thresholds in one place, so they are easy to change
FREEZE_TEMP = 35        # below this: frozen pipe risk
OVERHEAT_TEMP = 95      # above this: equipment failure
COMFORT_MIN = 65        # comfort range when someone is HOME
COMFORT_MAX = 75


def check_sensor(sensor, mode):
    """Decide if a sensor reading needs an alert.
    Returns (severity, category, message) or None if everything is fine."""
    value = sensor.current_value
    name = f"{sensor.location} {sensor.type.capitalize()}"

    if sensor.type == "motion":
        # Motion only matters when nobody should be home
        if value and mode == "AWAY":
            return ("HIGH", "SECURITY", f"Motion detected in {sensor.location} while in AWAY mode!")

    elif sensor.type == "door":
        if value == "OPENED" and mode == "AWAY":
            return ("HIGH", "SECURITY", f"{sensor.location} opened while in AWAY mode!")
        elif value == "OPENED" and mode == "SLEEP":
            # At night a door opening is suspicious, but someone may be home
            return ("MEDIUM", "SECURITY", f"{sensor.location} opened while in SLEEP mode!")

    elif sensor.type == "temperature":
        # Safety checks apply in every mode
        if value < FREEZE_TEMP:
            return ("CRITICAL", "SAFETY", f"{name} at {value}°F - frozen pipe risk!")
        elif value > OVERHEAT_TEMP:
            return ("CRITICAL", "SAFETY", f"{name} at {value}°F - equipment failure risk!")
        # Comfort check only when someone is HOME
        elif mode == "HOME" and (value < COMFORT_MIN or value > COMFORT_MAX):
            return ("LOW", "COMFORT", f"{name} at {value}°F is outside comfort range ({COMFORT_MIN}-{COMFORT_MAX}°F)")

    elif sensor.type == "smoke":
        if value:
            return ("CRITICAL", "SAFETY", f"Smoke detected in {sensor.location}! Fire risk!")

    return None  # no problem found


# --- Step 4: Functions -------------------------------------------------------

def generate_reading(sensor_type):
    """Return a realistic random value for a given sensor type."""
    if sensor_type == "motion":
        return random.random() < 0.2              # 20% chance of motion -> True/False
    elif sensor_type == "door":
        return "OPENED" if random.random() < 0.15 else "CLOSED"
    elif sensor_type == "temperature":
        if random.random() < 0.15:                # rare extreme value
            return random.choice([random.randint(25, 34), random.randint(96, 110)])
        return random.randint(60, 80)             # usually normal-ish
    elif sensor_type == "smoke":
        return random.random() < 0.05             # 5% chance of smoke


def format_reading(location, sensor_type, value):
    """Turn a raw value into a human-readable line like the sample output."""
    if sensor_type == "motion":
        text = "Motion detected" if value else "No activity"
        return f"[READING] {location} Motion: {text}"
    elif sensor_type == "door":
        return f"[READING] {location}: {value}"
    elif sensor_type == "temperature":
        status = "Normal" if COMFORT_MIN <= value <= COMFORT_MAX else "Out of range"
        return f"[READING] {location} Temperature: {value}°F ({status})"
    elif sensor_type == "smoke":
        return f"[READING] {location} Smoke: {'DETECTED' if value else 'CLEAR'}"


def log_event(message, time):
    """Store an event in the system log and print it."""
    line = f"[{time.strftime('%H:%M:%S')}] {message}"
    system_state["log"].append(line)
    print(f"[LOG] {line}")


def trigger_alert(severity, category, message, time):
    """Create an alert, store it, display it and log a notification."""
    alert = create_alert(severity, category, message, time)
    system_state["alerts"].append(alert)
    print(f"[ALERT!] 🚨 {severity}: {category}: {message}")
    log_event("Sending notification to homeowner...", time)


def handle_sensor(sensor, mode, time):
    """Print the sensor's current reading and trigger an alert if needed.
    Returns the alert category (e.g. "SECURITY") or None."""
    print(sensor.describe())
    result = sensor.isAbnormal(mode)
    if result is not None:
        severity, category, message = result     # "unpack" the tuple
        trigger_alert(severity, category, message, time)
        return category
    return None


def process_sensor(sensor, mode, time):
    """Take a NEW random reading for one sensor, then handle it."""
    sensor.read()
    return handle_sensor(sensor, mode, time)


def check_break_in(security_alert_count, time):
    """Edge case: several security sensors firing in the SAME minute
    is much more serious than one -> escalate to a break-in alert."""
    if security_alert_count >= 2:
        trigger_alert("CRITICAL", "SECURITY",
                      f"{security_alert_count} security sensors triggered at once - possible break-in!",
                      time)


# --- Step 5: Sensor class ----------------------------------------------------

class Sensor:
    """Blueprint for one sensor: its data (properties) + what it can do (methods)."""

    def __init__(self, sensor_id, location, sensor_type):
        # Runs once when a new Sensor object is created
        self.id = sensor_id
        self.location = location
        self.type = sensor_type        # "motion", "door", "temperature", "smoke"
        self.current_value = None      # no reading yet

    def read(self):
        """Take a new reading and remember it."""
        self.current_value = generate_reading(self.type)
        return self.current_value

    def isAbnormal(self, mode):
        """Return alert info (severity, category, message) or None."""
        return check_sensor(self, mode)

    def reset(self):
        """Forget the last reading (e.g. after an alert was handled)."""
        self.current_value = None

    def describe(self):
        """Formatted reading line for the console."""
        return format_reading(self.location, self.type, self.current_value)


def initialize_sensors():
    """Create the list of sensors installed in the Peterson vacation home."""
    return [
        Sensor("M1", "Living Room", "motion"),
        Sensor("D1", "Front Door", "door"),
        Sensor("T1", "Kitchen", "temperature"),
        Sensor("S1", "Bedroom", "smoke"),
        Sensor("S2", "Kids Bedroom", "smoke"),
    ]


# --- Step 6: Integrating everything (main simulation loop) -------------------

def run_simulation(mode, steps=3, seed=4, start=datetime(2026, 12, 1, 14, 30, 0)):
    """Run the simulator for a number of 1-minute time steps."""
    random.seed(seed)                 # fixed seed -> same "random" values every run
    system_state["mode"] = mode       # single source of truth for the mode
    sensors = initialize_sensors()

    print("=== HomeGuard Security System ===")
    print(f"Mode: {mode}")
    for step in range(steps):
        time = start + timedelta(minutes=step)   # each step = 1 minute later
        print(f"\nTime: {time.strftime('%H:%M:%S')}")
        security_alerts = 0
        for sensor in sensors:
            if process_sensor(sensor, system_state["mode"], time) == "SECURITY":
                security_alerts += 1
        check_break_in(security_alerts, time)
    print()


# --- Step 7: Testing with fixed cases ----------------------------------------

def run_fixed_cases():
    """Deterministic tests: we set the values by hand, so the expected
    result is known exactly and does not depend on randomness."""
    time = datetime(2026, 12, 1, 9, 0, 0)
    tests = [
        # (test name, mode, sensor, value)
        ("Security", "AWAY",  Sensor("D1", "Front Door", "door"), "OPENED"),
        ("Security", "HOME",  Sensor("D1", "Front Door", "door"), "OPENED"),   # no alert expected
        ("Security", "SLEEP", Sensor("D1", "Front Door", "door"), "OPENED"),
        ("Safety",   "HOME",  Sensor("T1", "Kitchen", "temperature"), 30),
        ("Safety",   "AWAY",  Sensor("T1", "Kitchen", "temperature"), 100),
        ("Safety",   "SLEEP", Sensor("S1", "Bedroom", "smoke"), True),
        ("Comfort",  "HOME",  Sensor("T1", "Kitchen", "temperature"), 80),
        ("Comfort",  "AWAY",  Sensor("T1", "Kitchen", "temperature"), 80),     # no alert expected
    ]
    print("=== Fixed test cases ===")
    for name, mode, sensor, value in tests:
        print(f"\n[TEST] {name} test, mode {mode}")
        sensor.current_value = value
        handle_sensor(sensor, mode, time)

    # Edge case: motion + door in the same minute while AWAY -> break-in
    print("\n[TEST] Edge case: two security sensors at once, mode AWAY")
    motion = Sensor("M1", "Living Room", "motion")
    door = Sensor("D1", "Front Door", "door")
    motion.current_value = True
    door.current_value = "OPENED"
    count = 0
    for sensor in [motion, door]:
        if handle_sensor(sensor, "AWAY", time) == "SECURITY":
            count += 1
    check_break_in(count, time)
    print()


if __name__ == "__main__":
    run_fixed_cases()
    for mode in ["AWAY", "HOME", "SLEEP"]:
        run_simulation(mode, steps=3)
    print(f"Total alerts: {len(system_state['alerts'])}, log lines: {len(system_state['log'])}")
