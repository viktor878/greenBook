if __name__ == "__main__":

    def factorial(n):
        if n < 0:
            return -1
        elif n == 0:
            return 1
        else:
            return n * factorial(n - 1)

    print(factorial(3))

    # n=3 / 3*(f(2))
    # n=2 / 2*(f(1))
    # n=1 / 1*(f(0))
    # return 1: 1*2*3=6
    # n=3 / output:3
    # n=100 / output:100
    # O(n)