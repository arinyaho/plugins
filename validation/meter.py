import sys


def display(value):
    return max(0, min(9, value))


if __name__ == "__main__":
    print(display(int(sys.argv[1])))
