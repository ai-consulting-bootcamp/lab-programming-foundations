# Lab Proof – HomeGuard Security System Simulator
**Author:** Sajesh Sankaranarayanan
**Lab:** M1.01 – Programming Foundation Exercises

## 1. Goal and artifact
**Goal:** <one sentence: what the simulator does>
**File changed:** [homeguard_system.ipynb](./homeguard_system.ipynb)

## 2. Input / run and evidence

### Checkpoint Evidence: Step 2
![alt text](image-4.png)

### Checkpoint Evidence: Step 3
![alt text](image-5.png)

### Checkpoint Evidence: Step 4 
![alt text](image-3.png)

### Checkpoint Evidence: Step 5
![alt text](image-7.png)

## 3. Final output
![alt text](image-9.png)

## 4. Failure, limitation or open question
#### Issue 1: Alerts not triggering:

![alt text](image.png)

#### Solution: This was fixed by replacing "pass" with "return alerts" at the end of the function
![alt text](image-1.png)

#### Issue 2: Fixed the below issue by passing alerts[0] to the trigger_alert function

![alt text](image-2.png)

## 5. Reusable rule for next lab
Test each function with known input before wiring everything together.