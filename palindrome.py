#You will be given a list of words, write a function to return all palindromes inside the list.

words = [
    'level',
    'world',
    'radar',
    'python',
    'madam',
    'pythonista',
    'civic',
    'noon',
    'rotor',
]
def palindorome (words):
    for word in words:
        if word == word [::-1]:
            print(f"{word}")
        else:
            print("NOT palindrome")



palindorome(words)