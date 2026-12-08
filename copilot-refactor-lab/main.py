def bubble_sort(values):
    """Sort a sequence in place using bubble sort.

    Args:
        values: A list of comparable values to sort.

    Returns:
        The sorted list.
    """
    end = len(values)

    while end > 1:
        new_end = 0

        for i in range(1, end):
            if values[i - 1] > values[i]:
                values[i - 1], values[i] = values[i], values[i - 1]
                new_end = i

        if new_end == 0:
            break

        end = new_end

    return values


def sum_of_squares(values):
    """Return the sum of the squares of all values.

    Args:
        values: An iterable of numbers.

    Returns:
        The sum of each value multiplied by itself.

    Note:
        This function has been simplified.
    """
    return sum(v * v for v in values)
