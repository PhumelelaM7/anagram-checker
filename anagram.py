def is_anagram(first, second):
    # Step 1: make both strings lowercase
    first = first.lower()
    second = second.lower()
    return sorted(first) == sorted(second)


print(is_anagram("Listen", "Silent"))

print(is_anagram("Hello", "World"))
