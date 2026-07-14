# Name: Samuel  Oyefusi (MS Robotics Engineering)
# Course: CS5007
# Mid Term Exam, Summer 2026- Question 3
"""
Question 3 solution, based on function_instructions.html given on canvas.

Implements:
    firstOcc(letter, st)
    encode(st)
    decode(st)
"""


def firstOcc(letter, st):
    """
    Returns the index of the first occurrence of the single-character
    string 'letter' in string 'st', or -1 if 'letter' does not appear in 'st'.
    """
    for i in range(len(st)):
        if st[i] == letter:
            return i
    return -1


def encode(st):
    """
    Takes a string 'st' and returns a list of the same length. Element i of
    the list is firstOcc(st[i], st): the index of the first occurrence, in
    st, of the character found at position i.
    """
    result = []
    for ch in st:
        result.append(firstOcc(ch, st))
    return result


def decode(st):
    """
    Takes a string 'st' and returns a dictionary whose keys are the values
    returned by firstOcc for each character of st, and whose values are the
    corresponding characters themselves.
    """
    dic = {}
    for ch in st:
        idx = firstOcc(ch, st)
        dic[idx] = ch
    return dic


if __name__ == "__main__":
    # Test from the instructions: encode
    x = encode('hello how are you?')
    print(x)

    # Test from the instructions: decode
    dic = decode('hello how are you?')
    print(dic)

    # Test from the instructions: reconstruct the string using encode + decode
    dic = decode('hello how are you?')
    x = encode('hello how are you?')
    for i in range(len(x)):
        if x[i] in dic:
            x[i] = dic[x[i]]
    print(x)