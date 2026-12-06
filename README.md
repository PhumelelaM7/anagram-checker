# Anagram Checker

A small Python program that checks whether two words are anagrams,
meaning they use exactly the same letters, like "Listen" and "Silent".

## How to run

python anagram.py

## How it works

The is_anagram function makes both words lowercase, sorts their letters,
and compares the results. If the sorted letters match, it returns True.
Otherwise it returns False.

## Example

is_anagram("Listen", "Silent")  # True
is_anagram("Hello", "World")    # False