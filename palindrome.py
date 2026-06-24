def is_palindrome(text: str) -> bool:
    cleaned = "".join(text.split()).lower()
    return cleaned == cleaned[::-1]

if __name__ == "__main__":
    user_word = input("Enter text to evaluate: ")
    if is_palindrome(user_word):
        print(f"'{user_word}' is a valid palindrome.")
    else:
        print(f"'{user_word}' is not a palindrome.")