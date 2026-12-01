# last attempt

# text = "[{()}]"
text = "((("
stack = []
result = True

for val in text:
    if val in "[{(":
        stack.append(val)
    elif val == "]":
        if not stack or stack[-1] != "[":
            result = False
            break
        stack.pop()

    elif val == "}":
        if not stack or stack[-1] != "{":
            result = False
            break
        stack.pop()
    elif val == ")":
        if not stack or stack[-1] != "(":
            result = False
            break
        stack.pop()


if stack:
    result = False

print(result)
