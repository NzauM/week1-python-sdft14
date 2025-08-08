#You will be given a list of words, write a function to return all palindromes inside the list.

words = ['mum', 'boy','Dad', 'racecar' , 'girl']

palindromes = [word for word in words if word.lower()  == word.lower()[::-1]]

print(palindromes)
