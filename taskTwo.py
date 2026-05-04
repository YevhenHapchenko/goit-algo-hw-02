from collections import deque

def is_palindrome(input_string):
    cleaned_string = "".join(input_string.split()).lower()
    char_deque = deque(cleaned_string)
    
    while len(char_deque) > 1:
        if char_deque.popleft() != char_deque.pop():
            return False
            
    return True

test_strings = [
    "Python",
    "12321"
]

for s in test_strings:
    result = "is palindrome" if is_palindrome(s) else "is not palindrome"
    print(f"'{s}': {result}")