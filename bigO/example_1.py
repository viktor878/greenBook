def foo(array):
    total_sum = 0
    product = 1

    for x in array:
        total_sum += x

    for x in array:
        product *= x

    print(f"sum = {total_sum}, product = {product}")


if __name__ == "__main__":
    array = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    foo(array)