import argparse
from math import factorial


def main():
    parser = argparse.ArgumentParser(
        description="Compute the factorial of a non-negative integer."
    )
    parser.add_argument("n", type=int, help="a non-negative integer")
    args = parser.parse_args()

    if args.n < 0:
        parser.error("n must be non-negative")

    print(factorial(args.n))


if __name__ == "__main__":
    main()
