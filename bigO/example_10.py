if __name__ == "__main__":

    prime = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47]
    n=17

    def is_prime(n):
        x = 2
        while x * x <= n:
            if n % x == 0:
                return False
            x += 1
        return True


    is_prime(n)

    # 1 iterace:
    # n=17 / 2*2=4<=17 / 17%2=1 == 0 -> x=2+1=3
    # 2 iterace:
    # n=3*3=9<=17 / 17%3=2 == 0 -> x=3+1=4
    # 3 iterace:
    # n=4*4=16<=17 / 17%4=1 == 0 -> x=4+1=5
    # 4 iterace:
    # n=5*5=25<=17 -> return True
    # Totaly
    # n=100 / output=10
    # n=10000 / output=100
    # O(√n)