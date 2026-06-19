def first_palindrome(words):
    for word in words:
        if word == word[::-1]:
            return word
    return ""

n = int(input("Enter number of words: "))
words = [input(f"Enter word {i+1}: ") for i in range(n)]
result = first_palindrome(words)
print(f"First palindrome: {result}")
