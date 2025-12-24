# Solution 1: Even or Odd
def even_or_odd(number):
    return "Even" if number % 2 == 0 else "Odd"
# Solution 2: Convert a Number to a String
def number_to_string(num):
    return str(num)
# Solution 3: Remove String Spaces
def no_space(x):
    return x.replace(" ", "")
# Solution 4: Vowel Count
def get_count(sentence):
    return sum(1 for ch in sentence.lower() if ch in "aeiou")

