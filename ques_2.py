
# Name: Samuel  Oyefusi (MS Robotics Engineering)
# Course: CS5007
# Mid Term Exam, Summer 2026- Question 2
def shallow_copy(lst):
    """
    Function name & arguments:
        'shallow_copy' takes one argument, 'lst', the list to be copied.

    Return value / side effects:
        Returns a brand-new outer list object. It does NOT modify its input
        argument. However, the elements placed into the new list are the
        SAME objects (references) as the elements of the original list, so
        if an element is itself a list, both the original and the copy end
        up pointing at that same inner list.

    Arguments:
        lst - the list to copy.

    Return value:
        Returns a NEW list.
        It does not modify the original list.

    Algorithm definition:
        Create a new outer list and copy the references of the
        elements from the original list into the new list.
        Nested lists are shared between the original and the copy.
    """
    return lst[:]


def deep_copy(lst):
    """
    Function name:
        deep_copy because it creates a recursive deep copy.

    Arguments:
        lst - the list to copy.

    Return value:
        Returns a NEW list.
        It does not modify the original list.

    Algorithm:
        Traverse the list element by element.
        If an element is itself a list, recursively copy it.
        Otherwise, copy the value into the new list.
    """
    result = []

    for item in lst:
        if isinstance(item, list):
            result.append(deep_copy(item))
        else:
            result.append(item)

    return result


# Tests

print("TEST 1: Regular nested list")

x = [[1, 2, 3], [4, 5, 6]]

sx = shallow_copy(x)
dx = deep_copy(x)

sx[0][0] = 100
dx[1][0] = 200

print("Original:", x)
print("Shallow :", sx)
print("Deep    :", dx)

# Test 1 Complete

print("\nTEST 2: Empty list")

x = []

sx = shallow_copy(x)
dx = deep_copy(x)

print("Original:", x)
print("Shallow :", sx)
print("Deep    :", dx)

# Test 2 Complete

print("\nTEST 3: List of empty lists")

x = [[], [], []]

sx = shallow_copy(x)
dx = deep_copy(x)

sx[0].append(10)

print("Original:", x)
print("Shallow :", sx)
print("Deep    :", dx)

# Test 3 Complete

print("\nTEST 4: One element (value)")

x = [7]

sx = shallow_copy(x)
dx = deep_copy(x)

print("Original:", x)
print("Shallow :", sx)
print("Deep    :", dx)

# Test 4 Complete

print("\nTEST 5: One element (sublist)")

x = [[7]]

sx = shallow_copy(x)
dx = deep_copy(x)

sx[0][0] = 50

print("Original:", x)
print("Shallow :", sx)
print("Deep    :", dx)

# Test 5 Complete