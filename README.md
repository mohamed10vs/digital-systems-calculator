# Digital Systems Calculator

A small command-line program in Python 3 for basic digital and electronics calculations. It runs as a text menu and needs no extra libraries. (If `pyfiglet` is installed, the screen titles use it. It is optional.)

## How to run

```
python3 main.py
```

## Menu options

| Option | What it does |
|--------|--------------|
| 1 | Ohm's Law: find V, I or R from the other two values |
| 2 | Series resistance: adds up any number of resistors |
| 3 | Parallel resistance: combines any number of resistors |
| 4 | Converts a decimal number to binary and hex |
| 5 | LED resistor: finds the resistor needed from Vs, Vf and current (mA) |
| 0 | Exit |

## Units and input

- Every question and result shows its unit: V (volt), A (ampere), mA (milliampere), ohm. Conversion shows Binary (base 2) and Hex (base 16).
- Input is checked. Letters, empty input, zero where it cannot be used (division), and out-of-range values do not crash the program. It asks again instead.
- Ctrl+C or end of input exits cleanly.

## Checked examples

| Test | Input | Result |
|------|-------|--------|
| Ohm's Law (V) | I = 3 A, R = 2 ohm | 6.00 V |
| Series | 100 + 220 | 320.00 ohm |
| Parallel | 100, 220 | 68.75 ohm |
| Decimal conversion | 45 | Binary 101101, Hex 2D |
| LED resistor | Vs = 9 V, Vf = 2 V, I = 20 mA | 350 ohm |
