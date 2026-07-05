import re
from collections import Counter


def count_specific_word(text, search_word):
    """
    Counts the number of occurrences of a specific word.
    Returns an integer.
    """
    if not text or not search_word:
        return 0

    words = re.findall(r"\b\w+\b", text.lower())

    count = 0

    # FOR LOOP (Required)
    for word in words:
        if word == search_word.lower():
            count += 1

    return count


def identify_most_common_word(text):
    """
    Returns the most common word.
    Empty string returns None.
    """
    if text.strip() == "":
        return None

    words = re.findall(r"\b\w+\b", text.lower())

    if not words:
        return None

    counter = Counter(words)

    return counter.most_common(1)[0][0]


def calculate_average_word_length(text):
    """
    Returns average word length as float.
    Empty string returns 0.
    """
    words = re.findall(r"\b\w+\b", text)

    if len(words) == 0:
        return 0

    total = 0

    # FOR LOOP
    for word in words:
        total += len(word)

    return total / len(words)


def count_paragraphs(text):
    """
    Paragraphs are separated by blank lines.
    Empty string returns 1.
    """
    if text.strip() == "":
        return 1

    paragraphs = [p for p in text.split("\n\n") if p.strip()]

    return len(paragraphs)


def count_sentences(text):
    """
    Counts sentences using ., ! and ?
    Empty string returns 1.
    """
    if text.strip() == "":
        return 1

    sentences = re.findall(r'[^.!?]+[.!?]', text)

    return len(sentences)


def main():

    print("==== TEXT ANALYSIS PROGRAM ====\n")

    article = input("Enter the news article:\n")

    while True:  # REQUIRED WHILE LOOP

        print("\nChoose an option")
        print("1. Count specific word")
        print("2. Identify most common word")
        print("3. Average word length")
        print("4. Count paragraphs")
        print("5. Count sentences")
        print("6. Exit")

        choice = input("Enter choice: ")

        if choice == "1":

            search = input("Enter word to search: ")

            result = count_specific_word(article, search)

            print(f"'{search}' appears {result} time(s).")

        elif choice == "2":

            print("Most common word:", identify_most_common_word(article))

        elif choice == "3":

            print("Average word length:",
                  calculate_average_word_length(article))

        elif choice == "4":

            print("Paragraphs:",
                  count_paragraphs(article))

        elif choice == "5":

            print("Sentences:",
                  count_sentences(article))

        elif choice == "6":

            print("Program ended.")

            break

        else:

            print("Invalid choice.")


if __name__ == "__main__":
    main()