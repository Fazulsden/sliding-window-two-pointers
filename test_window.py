from window import max_sum_window, min_subarray_len, three_sum, max_area, longest_ones

assert max_sum_window([2, 1, 5, 1, 3, 2], 3) == 9
assert max_sum_window([1, 2], 3) is None
assert min_subarray_len(7, [2, 3, 1, 2, 4, 3]) == 2
assert min_subarray_len(11, [1, 1, 1, 1]) == 0
assert three_sum([-1, 0, 1, 2, -1, -4]) == [[-1, -1, 2], [-1, 0, 1]]
assert three_sum([0, 0, 0, 0]) == [[0, 0, 0]]
assert three_sum([1, 2]) == []
assert max_area([1, 8, 6, 2, 5, 4, 8, 3, 7]) == 49
assert longest_ones([1, 1, 1, 0, 0, 0, 1, 1, 1, 1, 0], 2) == 6
assert longest_ones([0, 0], 0) == 0
print("all checks passed")
