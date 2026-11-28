import sys


def display(value):
    return max(0, min(10, value))


if __name__ == "__main__":
    print(display(int(sys.argv[1])))
