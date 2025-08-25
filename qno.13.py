'''13. Write a program that reads a text and counts the frequency of each character (excluding
spaces and special characters) using a dictionary.'''
def count_character_frequency(text):
    f = {}
    for c in text:
        if c.isalpha():
            cl = c.lower()
            f[cl] = f.get(cl, 0) + 1
    return f

text1 = input("Enter the sentence:")
print(f" {count_character_frequency(text1)}\n")


