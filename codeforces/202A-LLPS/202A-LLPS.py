s = input()
letter = max(s)
answer = ""
for char in s:
    if char == letter:
        answer = answer + char
print(answer)