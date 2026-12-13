def valid_paranthesis(s):
    stack = []
    end_to_start = {"}":"{","]":"[",")":"("}
    for char in s:
        if char in end_to_start:
            if stack and stack[-1] == end_to_start[char]:
                stack.pop()
            else:
                return False
        else:
            stack.append(char)
    return stack == []
print(valid_paranthesis("{()}"))