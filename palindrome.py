def isPalindrome(word: str) -> bool:
    #Recursively checks if a word is a palindrome.
    # Base case: empty string or single character is a palindrome
    if len(word) <= 1:
        return True

    # Check if the first and last characters match
    if word[0] == word[-1]:
        # Recursive step: check the substring without the first and last characters
        return isPalindrome(word[1:-1])

    return False


# Example usage for testing
if __name__ == "__main__":
    test_words = ["pop", "rotator", "hello", "step on no pets", "racecar"]
    print("Testing Palindrome Function:")
    for w in test_words:
        print(f"'{w}': {isPalindrome(w)}")
