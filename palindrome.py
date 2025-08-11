#You will be given a list of words, write a function to return all palindromes inside the list.

words = ["level", "world", "radar", "python", "madam"]
def find_palindromes(words):
    palindromes = []
    for word in words:
        if word == word[::-1]:
            palindromes.append(word)
    return palindromes


print(find_palindromes(words))
Footer
