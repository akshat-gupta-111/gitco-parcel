"""Calculate delivery fees in cents for the checkout."""
import argparse


def shipping(subtotal, remote=False):
    if subtotal < 0:
        raise ValueError("Subtotal must be positive or zero")
    return (0 if subtotal >= 5000 else 500) + (300 if remote else 0)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("subtotal", type=int, help="Order value in cents")
    parser.add_argument("--remote", action="store_true")
    args = parser.parse_args()
    print(shipping(args.subtotal, args.remote))
