if __name__ == "__main__":

    def permutation(s):
        permutation_helper(s, "")


    def permutation_helper(s, prefix):
        if len(s) == 0:
            print(prefix)
        else:
            for i in range(len(s)):
                rem = s[:i] + s[i + 1:]
                permutation_helper(rem, prefix + s[i])

    permutation("ABC")

    # permutation(s="ABC")

    # permutation_helper(s="ABC", prefix="")
    # if 3 == 0 -> pass
    # else: i=0 / prefix="" / rem=""+"BC" / permutation_helper(s="BC", prefix="")

    # permutation_helper(s="BC", prefix="")
    # if 3 == 0 -> pass
    # else: i=0 /