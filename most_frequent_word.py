import string


def findMostFrequentWord(inputList1: list[str], inputList2: list[str]) -> str:
    # Finds the second most frequent word in inputList1 that is not in inputList2.
    if not inputList1:
        return ""

    # Frequency dictionary
    counts = {}
    # Track last index for tie-breaking
    last_indices = {}

    exclude_set = set(inputList2)

    for i, word in enumerate(inputList1):
        if word in exclude_set:
            continue

        counts[word] = counts.get(word, 0) + 1
        last_indices[word] = i

    # Create a list of tuples: (word, count, last_index)
    candidates = []
    for word, count in counts.items():
        candidates.append((word, count, last_indices[word]))

    candidates.sort(key=lambda x: (x[1], x[2]), reverse=True)

    if len(candidates) < 2:
        return "Not enough words to find the second most frequent."

    # Return the word of the second item
    return candidates[1][0]


def findMostFrequentWordInText(text: str) -> str:
    """
    Converts text to an array of words and returns the most frequent word
    not in the excluded list.
    """
    excluded_words = {"a", "the", "in", "of", "and", "to", "be", "is"}

    # Remove punctuation
    translator = str.maketrans('', '', string.punctuation)
    clean_text = text.translate(translator)

    words = clean_text.split()

    counts = {}

    for w in words:
        w_lower = w.lower()  # Case insensitive comparison for exclusion and counting
        if w_lower in excluded_words:
            continue

        # We might want to return the original casing or the lower case?
        # Example output is "way" (lowercase).
        counts[w_lower] = counts.get(w_lower, 0) + 1

    # Find max
    # No specific tie-break mentioned for this part, assuming standard max
    if not counts:
        return ""

    most_frequent = max(counts, key=counts.get)
    return most_frequent


if __name__ == "__main__":
    # Test Part A
    l1 = ["apple", "banana", "apple", "orange", "banana", "grape", "banana", "orange"]
    l2 = ["grape"]

    print(f"2nd Most Frequent: {findMostFrequentWord(l1, l2)}")

    # Test Part B
    text_input = "This is the way. The way is shut. The door is the end."
    print(f"Most Frequent in Text: {findMostFrequentWordInText(text_input)}")