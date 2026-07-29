
if __name__ == "__main__":

    array = ["cab", "dog", "ba"]
    a="number of strings = 3"
    s="length each string = 3"

    action_1="sorting each string"
    array1 = \
        [
            "abc",
            "dgo",
            "ab"
        ]
    O_sorting_each_string = "s log s"
    O_sorting_all_strings = "a * s * log s"

    action_2="sorting full array"
    array2 = \
        [
            "ab",
            "abc",
            "dgo"
        ]
    O_sorting_all_array = "a log a"
    O_each_comparing_for_array_sorting = "s"
    O_full_action_2 = "s * a * log a"

    O_of_both_actions = "a * s log s + s * a * log a"
    O_result_of_both_actions = "a * s (log s + log a)"