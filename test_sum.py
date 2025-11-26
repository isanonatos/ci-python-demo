from sum import sum_two_numbers

def test_sum_integers():
    assert sum_two_numbers(1, 2) == 3

def test_sum_negatives():
    assert sum_two_numbers(-1, 5) == 4

def test_sum_floats():
    assert sum_two_numbers(2.5, 3.5) == 6.0