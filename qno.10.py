'''10. Write a Python function that accepts a sentence and returns a set of all unique vowels
used.'''
def find_unique_vowels(sentence):
    vowels = {'a', 'e', 'i', 'o', 'u'}
    found_vowels = set()
    for char in sentence.lower():
        if char in vowels:
            found_vowels.add(char)
    return found_vowels

sentence1 =input("Enter the sentence:")
unique_vowels1 = find_unique_vowels(sentence1)
print(f"Sentence: '{sentence1}'")
print(f"Unique vowels: {unique_vowels1}\n")






