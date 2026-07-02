"""Print various star (*) patterns."""


def square(n):
    for _ in range(n):
        print("* " * n)


def left_triangle(n):
    for i in range(1, n + 1):
        print("* " * i)


def right_triangle(n):
    for i in range(1, n + 1):
        print(" " * (n - i) + "* " * i)


def pyramid(n):
    for i in range(1, n + 1):
        print(" " * (n - i) + "* " * i)


def inverted_pyramid(n):
    for i in range(n, 0, -1):
        print(" " * (n - i) + "* " * i)


def diamond(n):
    pyramid(n)
    inverted_pyramid(n - 1)


def hollow_square(n):
    for i in range(n):
        for j in range(n):
            if i in (0, n - 1) or j in (0, n - 1):
                print("*", end=" ")
            else:
                print(" ", end=" ")
        print()


def hollow_triangle(n):
    for i in range(1, n + 1):
        for j in range(1, i + 1):
            if j == 1 or j == i or i == n:
                print("*", end=" ")
            else:
                print(" ", end=" ")
        print()


def number_pyramid(n):
    for i in range(1, n + 1):
        print(" " * (n - i) + " ".join(str(k) for k in range(1, i + 1)))


if __name__ == "__main__":
    size = 5

    print("Square:")
    square(size)

    print("\nLeft-aligned triangle:")
    left_triangle(size)

    print("\nRight-aligned triangle:")
    right_triangle(size)

    print("\nPyramid:")
    pyramid(size)

    print("\nInverted pyramid:")
    inverted_pyramid(size)

    print("\nDiamond:")
    diamond(size)

    print("\nHollow square:")
    hollow_square(size)

    print("\nHollow triangle:")
    hollow_triangle(size)

    print("\nNumber pyramid:")
    number_pyramid(size)
