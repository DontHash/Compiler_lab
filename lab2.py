def check_valid(string):
    length = len(string)

    # Check invalid characters
    for ch in string:
        if ch not in ['a', 'b', 'e']:
            return False

    # Handle epsilon (e)
    if length == 1 and string[0] == 'e':
        return False  # epsilon is invalid

    # Must be at least 2 characters
    if length < 2:
        return False

    start = string[0]
    end = string[-1]

    # Valid if starts and ends differently (a...b or b...a)
    if (start == 'a' and end == 'b') or (start == 'b' and end == 'a'):
        return True

    return False


# Main program
string = input("Enter string: ")

print("\n-----------------------------")
print(f"Input String : {string}")
print("-----------------------------")

if check_valid(string):
    print("Result       : VALID STRING")
else:
    print("Result       : INVALID STRING")

print("-----------------------------\n")