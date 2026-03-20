def fib(num: int) -> int:
    """Compute Fibonacci(num) iteratively."""
    if num < 0:
        raise ValueError("num must be >= 0")

    x, y = 0, 1
    for _ in range(num):
        x, y = y, x + y
    return x


def run() -> None:
    count = 10
    out = []
    for i in range(count):
        out.append(fib(i))

    print("First 10 Fibonacci numbers:")
    print(out)


if __name__ == "__main__":
    run()
