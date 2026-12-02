# HomeGuard Lab Proof

**Author:** Alex Dragon

[Open the HomeGuard notebook](./homeguard_system.ipynb). Run all cells to reproduce the security, safety, and comfort scenarios.

## Security test input

I ran one cycle in `AWAY` mode. Living room motion and front door open were both `True`. The hallway was 70°F, and kitchen smoke was `False`.

## Output

```text
11:11:01 | Mode: AWAY
living room | motion: True
ALARM [HIGH]: Motion detected while away
front door | door: True
ALARM [HIGH]: Door detected while away
hallway | temperature: 70
kitchen | smoke: False
ALARM [CRITICAL]: Multiple security sensors triggered: possible break-in
```

The simulator reported both individual security alerts and a critical alert because the motion and door sensors triggered in the same cycle.

## Failure and fix

I got a `NameError` when I called `create_sensor()` before Python had run its definition. I put the definition above the call and ran the cells in order. The notebook then ran from top to bottom without errors.
