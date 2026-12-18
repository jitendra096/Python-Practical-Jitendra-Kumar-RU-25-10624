# Name: Himanshu Kumar
# Roll Number: RU-25-10585
# Unit: 2
# Question Number: 2.2 - Functional Data Pipeline & Recursive Toolkit

TOTAL_OPERATIONS = 0  # Global variable tracking total operations executed


def record_operation():
    """Increment global operation counter."""
    global TOTAL_OPERATIONS
    TOTAL_OPERATIONS += 1


def fibonacci(n: int) -> int:
    """Recursive nth Fibonacci number."""
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)


def factorial(n: int) -> int:
    """Recursive factorial."""
    if n <= 1:
        return 1
    return n * factorial(n - 1)


def recursive_sum(lst: list) -> float:
    """Recursive sum of a list."""
    if not lst:
        return 0
    return lst[0] + recursive_sum(lst[1:])


def binary_search(arr: list, target: int, low: int = 0, high: int = None) -> int:
    """Recursive binary search demonstrating default arguments."""
    if high is None:
        high = len(arr) - 1
    if low > high:
        return -1
    mid = (low + high) // 2
    if arr[mid] == target:
        return mid
    elif arr[mid] > target:
        return binary_search(arr, target, low, mid - 1)
    else:
        return binary_search(arr, target, mid + 1, high)


def data_pipeline(numbers: list, discount_pct: float = 10.0) -> dict:
    """Transform list using lambda, filter(), and map()."""
    record_operation()
    non_negative = list(filter(lambda x: x >= 0, numbers))
    evens = list(filter(lambda x: x % 2 == 0, non_negative))
    discounted = list(map(lambda x: round(x * (1 - discount_pct / 100), 2), non_negative))
    squared = list(map(lambda x: x ** 2, evens))
    return {
        "cleaned_non_negative": non_negative,
        "evens": evens,
        "discounted": discounted,
        "squared_evens": squared,
    }


def main():
    while True:
        print("\n" + "=" * 55)
        print("  FUNCTIONAL DATA PIPELINE & RECURSIVE TOOLKIT")
        print("=" * 55)
        print("1. Fibonacci Sequence")
        print("2. Factorial")
        print("3. Recursive List Sum & Binary Search")
        print("4. Functional Data Pipeline (lambda/filter/map)")
        print("5. View Total Operations (Global Scope)")
        print("6. Exit")

        choice = input("Enter choice (1-6): ").strip()
        if choice == "1":
            n = int(input("Enter number of terms: "))
            record_operation()
            seq = [fibonacci(i) for i in range(n)]
            print("Fibonacci:", seq)
        elif choice == "2":
            n = int(input("Enter non-negative integer: "))
            record_operation()
            print(f"{n}! = {factorial(n)}")
        elif choice == "3":
            raw = input("Enter space-separated integers: ").strip() or "10 3 25 7 18 42"
            nums = sorted(int(x) for x in raw.split())
            target = int(input("Enter target to search: "))
            record_operation()
            print("Sorted list :", nums)
            print("List Sum    :", recursive_sum(nums))
            idx = binary_search(arr=nums, target=target)  # Keyword arguments
            print(f"Binary Search index for {target}: {idx}")
        elif choice == "4":
            raw = input("Enter numbers (can include negatives): ").strip() or "-5 10 15 -2 20 8 3"
            nums = [int(x) for x in raw.split()]
            disc = float(input("Discount % (default 10): ").strip() or 10)
            result = data_pipeline(nums, discount_pct=disc)
            for k, v in result.items():
                print(f"{k:<22}: {v}")
        elif choice == "5":
            print(f"Total Operations Executed (Global): {TOTAL_OPERATIONS}")
        elif choice == "6":
            print(f"Exiting. Total operations performed: {TOTAL_OPERATIONS}")
            break
        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()
