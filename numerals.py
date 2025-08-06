romanInt = {
    'I': 1,
    'V': 5,
    'X': 10,
    'L': 50,
    'C': 100,
    'D': 500,
    'M': 1000
}

def romanToInt(s):
    value = 0
    i = 0
    while i < len(s):
        if i + 1 < len(s) and romanInt[s[i]] < romanInt[s[i + 1]]:
            value += romanInt[s[i + 1]] - romanInt[s[i]]
            i += 2
        else:
            value += romanInt[s[i]]
            i += 1
    return value

output = romanToInt("III")
output2 = romanToInt("LVIII")
output3 = romanToInt("MCMXCIV")
print(output) 
print(output2) 
print(output3) 




def isValid(s):
    stack = []
    bracket_map = {')': '(', '}': '{', ']': '['}

    for char in s:
        if char in bracket_map.values():
            stack.append(char)  # It's an opening bracket
        elif char in bracket_map:
            if not stack or stack.pop() != bracket_map[char]:
                return False  # No match or wrong match
        else:
            return False  # Invalid character (not a bracket)

    return len(stack) == 0  # All brackets must be closed


output4 = isValid("()")
output4 = isValid("()[]{}")
output4 = isValid("()")
print(output4)
print(output4)
print(output4)