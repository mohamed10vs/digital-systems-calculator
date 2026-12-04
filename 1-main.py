def ohm():
    print("1) V   2) I   3) R")
    c = input("Choose: ")
    if c == "1":
        i = float(input("I (A): "))
        r = float(input("R (ohm): "))
        print(f"V = {i * r:.2f} V")
    elif c == "2":
        v = float(input("V (V): "))
        r = float(input("R (ohm): "))
        print(f"I = {v / r:.4f} A")
    elif c == "3":
        v = float(input("V (V): "))
        i = float(input("I (A): "))
        print(f"R = {v / i:.2f} ohm")


def series():
    n = int(input("How many resistors: "))
    total = 0
    for k in range(n):
        total += float(input(f"R{k+1}: "))
    print(f"R total = {total:.2f} ohm")


def parallel():
    n = int(input("How many resistors: "))
    inv = 0
    for k in range(n):
        inv += 1 / float(input(f"R{k+1}: "))
    print(f"R total = {1 / inv:.2f} ohm")


def convert():
    num = int(input("Decimal number: "))
    print(f"Binary: {bin(num)[2:]}")
    print(f"Hex: {hex(num)[2:].upper()}")


def led():
    vs = float(input("Vs (V): "))
    vf = float(input("Vf (V): "))
    i = float(input("I (mA): ")) / 1000
    if i <= 0:
        print("Current must be more than 0")
    elif vf >= vs:
        print("Vf must be less than Vs - check your numbers")
    else:
        print(f"R = {(vs - vf) / i:.0f} ohm")


def main():
    while True:
        print("\n=== Digital Systems Calculator ===")
        print("1) Ohm's Law")
        print("2) Series resistance")
        print("3) Parallel resistance")
        print("4) Decimal to Binary/Hex")
        print("5) LED resistor")
        print("0) Exit")
        c = input("Choice: ")
        if c == "1":
            ohm()
        elif c == "2":
            series()
        elif c == "3":
            parallel()
        elif c == "4":
            convert()
        elif c == "5":
            led()
        elif c == "0":
            break
        else:
            print("Wrong choice")


main()
