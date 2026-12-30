from python.metrics import calculate_average, calculate_total


def test_calculate_average():
    values = [10, 20, 30, 40]

    result = calculate_average(values)

    assert result == 25


def test_calculate_average_empty_list():
    values = []

    result = calculate_average(values)

    assert result == 0


def test_calculate_average_single_value():
    values = [15]

    result = calculate_average(values)

    assert result == 15
def test_calculate_total():
    values = [10, 20, 30]
    result = calculate_total(values)
    assert result == 60