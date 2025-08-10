#You will be given a list of words, write a function to return all palindromes inside the list.

words = [
    "racecar",
    "python",
    "level",
    "banana",
    "radar",
    "world",
    "civic",
    "hello",
    "madam",
    "apple"
]

def palindorome (words):
    for word in words:
        if word == word [::-1]:
            print(f"{word}")
        else:
            print("NOT palindrome")



palindorome(words)