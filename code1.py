def fibonacci(n: int) -> int:
    """Return the nth Fibonacci number (0-indexed)."""
    if n < 0:
        raise ValueError("n must be >= 0")

    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a


def main() -> None:
    n = 10
    values = [fibonacci(i) for i in range(n)]
    print(f"First {n} Fibonacci numbers:")
    print(values)


if __name__ == "__main__":
    main()
