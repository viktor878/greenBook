def print_pairs(array):
    for i in range(len(array)):
        for j in range(len(array)):
            print(array[i], array[j])

if __name__ == "__main__":
    array = [1, 2, 3]
    print_pairs(array)