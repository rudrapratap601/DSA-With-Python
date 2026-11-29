"""
Find is the string palindrome or not
"""

def is_palindrome(word: str, left: int, right: int) -> bool:

    if left >= right:
        return True

    if word[left] != word[right]:
        return False

    return is_palindrome(word, left + 1, right - 1)


word = "Madam"
clean_word = word.lower()

if is_palindrome(word, 0, len(word) - 1):
    print("Palindrome")
else:
    print("Not Palindrome")