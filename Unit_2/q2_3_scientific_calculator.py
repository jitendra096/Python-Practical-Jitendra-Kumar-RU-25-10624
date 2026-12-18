# Name: Himanshu Kumar
# Roll Number: RU-25-10585
# Unit: 2
# Question Number: 2.3 - Fault-Tolerant Scientific Calculator & Logger

import math


class NegativeSqrtError(Exception):
    """Custom exception raised when taking the square root of a negative number."""
    pass


def main():
    history = []

    while True:
        print("\n" + "=" * 55)
        print("  FAULT-TOLERANT SCIENTIFIC CALCULATOR & LOGGER")
        print("=" * 55)
        print("1. Add (+)")
        print("2. Subtract (-)")
        print("3. Multiply (*)")
        print("4. Divide (/)")
        print("5. Power (x^y)")
        print("6. Square Root (sqrt)")
        print("7. Natural Logarithm (ln)")
        print("8. Trigonometry (sin / cos / tan in degrees)")
        print("9. View Calculation History")
        print("10. Exit")

        choice = input("Select operation (1-10): ").strip()
        if choice == "10":
            print("Goodbye!")
            break
        elif choice == "9":
            print("\n--- CALCULATION HISTORY ---")
            if not history:
                print("No valid calculations yet.")
            for i, entry in enumerate(history, 1):
                print(f"{i}. {entry['expr']} = {entry['result']}")
            continue

        expr = ""
        result = None
        audit_ok = False

        try:
            if choice in {"1", "2", "3", "4", "5"}:
                a = float(input("Enter first number : "))
                b = float(input("Enter second number: "))
                if choice == "1":
                    expr, result = f"{a} + {b}", a + b
                elif choice == "2":
                    expr, result = f"{a} - {b}", a - b
                elif choice == "3":
                    expr, result = f"{a} * {b}", a * b
                elif choice == "4":
                    expr, result = f"{a} / {b}", a / b
                elif choice == "5":
                    expr, result = f"{a} ^ {b}", math.pow(a, b)
            elif choice == "6":
                a = float(input("Enter number: "))
                if a < 0:
                    raise NegativeSqrtError("Cannot compute square root of a negative number.")
                expr, result = f"sqrt({a})", math.sqrt(a)
            elif choice == "7":
                a = float(input("Enter positive number: "))
                if a <= 0:
                    raise ValueError("Logarithm is only defined for positive numbers.")
                expr, result = f"ln({a})", math.log(a)
            elif choice == "8":
                func = input("Enter function (sin/cos/tan): ").strip().lower()
                deg = float(input("Enter angle in degrees: "))
                rad = math.radians(deg)
                if func == "sin":
                    expr, result = f"sin({deg}°)", math.sin(rad)
                elif func == "cos":
                    expr, result = f"cos({deg}°)", math.cos(rad)
                elif func == "tan":
                    expr, result = f"tan({deg}°)", math.tan(rad)
                else:
                    raise ValueError(f"Unsupported trigonometric function: {func}")
            else:
                raise ValueError("Invalid menu choice.")
        except NegativeSqrtError as e:
            print(f"[Custom Error] {e}")
        except ZeroDivisionError:
            print("[ZeroDivisionError] Division by zero is not allowed.")
        except OverflowError:
            print("[OverflowError] Result is too large to represent.")
        except ValueError as e:
            print(f"[ValueError] {e}")
        else:
            audit_ok = True
            print(f"Result: {expr} = {result:.6g}")
            history.append({"expr": expr, "result": round(result, 6)})
        finally:
            status = "SUCCESS" if audit_ok else "FAILED/HANDLED"
            print(f"[Audit Status] Operation status: {status}")


if __name__ == "__main__":
    main()
