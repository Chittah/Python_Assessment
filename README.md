# Python Text Analysis Assessment

## Overview

This project is a Python program that performs various text analysis tasks on a news article. The program allows a user to enter a news article and then analyze its contents through a menu-driven interface.

The application demonstrates the use of Python functions, loops, conditional statements, regular expressions, and good programming practices.

---

## Features

The program performs the following analyses:

* Count the number of occurrences of a specific word.
* Identify the most common word in the article.
* Calculate the average word length.
* Count the number of paragraphs.
* Count the number of sentences.
* Display results through an interactive menu.

---

## Project Structure

```
pythonAssessment/
│
├── pythonAssessment.py
├── README.md
└── .gitignore
```

---

## Requirements

* Python 3.10 or later

No external libraries are required.

The project uses only Python standard libraries:

* re
* collections

---

## Installation

Clone the repository:

```bash
git clone https://github.com/YOUR_USERNAME/pythonAssessment.git
```

Navigate into the project directory:

```bash
cd pythonAssessment
```

---

## Running the Program

Run the application using:

```bash
python pythonAssessment.py
```

or

```bash
python3 pythonAssessment.py
```

depending on your Python installation.

---

## Program Functions

### count_specific_word(text, search_word)

Counts the number of times a specific word appears in the text.

Returns:

* Integer

Example:

```
Text:
Python is fun. Python is powerful.

Search:
Python

Output:
2
```

---

### identify_most_common_word(text)

Returns the most frequently occurring word.

Returns:

* String
* None if the text is empty

---

### calculate_average_word_length(text)

Calculates the average length of all words in the text.

Returns:

* Float

Punctuation is ignored.

---

### count_paragraphs(text)

Counts paragraphs separated by blank lines.

Returns:

* Integer

An empty string returns 1.

---

### count_sentences(text)

Counts sentences using:

* .
* !
* ?

Returns:

* Integer

An empty string returns 1.

---

## Example

Example article:

```
Python is a popular programming language.
Python is easy to learn.

Many developers enjoy using Python.
```

Menu:

```
1. Count specific word
2. Identify most common word
3. Average word length
4. Count paragraphs
5. Count sentences
6. Exit
```

Example Output:

```
Enter word:
Python

Python appears 3 time(s).

Most common word:
python

Average word length:
5.12

Paragraphs:
2

Sentences:
3
```

---

## Programming Concepts Used

* Functions
* Variables
* For loops
* While loops
* If/elif/else statements
* Regular expressions
* Lists
* Python dictionaries (Counter)
* User input
* String manipulation

---

## Edge Cases

The program correctly handles:

* Empty text
* Missing search words
* Empty paragraphs
* Text containing punctuation
* Multiple spaces
* Multiple paragraphs

---


