import os

try:
    import pyfiglet
except ImportError:
    pyfiglet = None


def clear():
    os.system("cls" if os.name == "nt" else "clear")


def title(text):
    clear()
    if pyfiglet:
        print(pyfiglet.figlet_format(text))
    else:
        print(f"=== {text} ===")


def pause():
    try:
        input("Press Enter to continue ...")
    except (EOFError, KeyboardInterrupt):
        pass


def ask_choice(msg):
    try:
        return input(msg).strip()
    except (EOFError, KeyboardInterrupt):
        print()
        return None


def ask_float(msg, positive=False, non_zero=False):
    while True:
        try:
            raw = input(msg).strip().replace(",", ".")
            x = float(raw)
        except ValueError:
            print("Please enter a number, try again.")
            continue
        except (EOFError, KeyboardInterrupt):
            print()
            return None
        if x != x or x in (float("inf"), float("-inf")):
            print("That number is not valid, try again.")
        elif positive and x <= 0:
            print("The number must be greater than 0.")
        elif non_zero and x == 0:
            print("The number must not be 0.")
        else:
            return x


def ask_int(msg, minimum=None, maximum=None):
    while True:
        try:
            x = int(input(msg).strip())
        except ValueError:
            print("Please enter a whole number, try again.")
            continue
        except (EOFError, KeyboardInterrupt):
            print()
            return None
        if minimum is not None and x < minimum:
            print(f"The number must be at least {minimum}.")
        elif maximum is not None and x > maximum:
            print(f"The number must be at most {maximum}.")
        else:
            return x


def ohm():
    title("ohm")
    print("1) V (volt)   2) I (ampere)   3) R (ohm)")
    c = ask_choice("Choose: ")
    if c is None:
        return
    if c == "1":
        i = ask_float("I - current (A): ")
        if i is None:
            return
        r = ask_float("R - resistance (ohm): ", positive=True)
        if r is None:
            return
        print(f"V = {i * r:g} V (volt)")
    elif c == "2":
        v = ask_float("V - voltage (V): ")
        if v is None:
            return
        r = ask_float("R - resistance (ohm): ", positive=True)
        if r is None:
            return
        print(f"I = {v / r:g} A  ({v / r * 1000:g} mA)")
    elif c == "3":
        v = ask_float("V - voltage (V): ")
        if v is None:
            return
        i = ask_float("I - current (A): ", non_zero=True)
        if i is None:
            return
        print(f"R = {v / i:g} ohm")
    else:
        print("Wrong choice")
    pause()


def series():
    title("series")
    n = ask_int("How many resistors: ", minimum=1, maximum=1000)
    if n is None:
        return
    total = 0
    for k in range(n):
        r = ask_float(f"R{k+1} (ohm): ", positive=True)
        if r is None:
            return
        total += r
    print(f"R total = {total:g} ohm")
    pause()


def parallel():
    title("parallel")
    n = ask_int("How many resistors: ", minimum=1, maximum=1000)
    if n is None:
        return
    inv = 0
    for k in range(n):
        r = ask_float(f"R{k+1} (ohm): ", positive=True)
        if r is None:
            return
        inv += 1 / r
    print(f"R total = {1 / inv:g} ohm")
    pause()


def convert():
    title("convert")
    num = ask_int("Decimal number (base 10): ", minimum=0)
    if num is None:
        return
    print(f"Binary (base 2): {bin(num)[2:]}")
    print(f"Hex (base 16): {hex(num)[2:].upper()}")
    pause()


def led():
    title("led")
    vs = ask_float("Vs - source voltage (V): ", positive=True)
    if vs is None:
        return
    while True:
        vf = ask_float("Vf - LED forward voltage (V): ", positive=True)
        if vf is None:
            return
        if vf >= vs:
            print("Vf must be less than Vs, try again.")
        else:
            break
    i = ask_float("I - LED current (mA): ", positive=True)
    if i is None:
        return
    print(f"R = {(vs - vf) / (i / 1000):.0f} ohm")
    pause()


def main():
    while True:
        title("Digital Calc")
        print("1) Ohm's Law")
        print("2) Series resistance")
        print("3) Parallel resistance")
        print("4) Decimal to Binary/Hex")
        print("5) LED resistor")
        print("0) Exit")
        c = ask_choice("Choice: ")
        if c is None:
            print("Goodbye")
            break
        try:
            if c == "1": ohm()
            elif c == "2": series()
            elif c == "3": parallel()
            elif c == "4": convert()
            elif c == "5": led()
            elif c == "0":
                print("Goodbye")
                break
            else:
                print("Wrong choice")
                pause()
        except Exception as e:
            print(f"Something went wrong: {e}")
            pause()


if __name__ == "__main__":
    main()
