## v1 problem 1 -------------------------------------------------------------------------------------------------------------
def count_mississippi(limit):
    for num in range(1, limit):
        print( f"{num} mississippi")

count_mississippi(6)

## v1 problem 2 -------------------------------------------------------------------------------------------------------------
def swap_ends(my_str):
    if len(my_str) <= 1:
        return my_str
    
    return my_str[-1] + my_str[1:-1] + my_str[0]

string = "hello"
print(swap_ends(string))

## v1 problem 3 -------------------------------------------------------------------------------------------------------------
def is_panagram(sentence):
    alphabet = set("abcdefghijklmnopqrstuvwxyz")
    sentence_set = set(sentence.lower())
    
    return alphabet.issubset(sentence_set)

sentence = "The quick brown fox jumps over the lazy dog"
sentence2 = "The dog jumped"
print(is_panagram(sentence))
print(is_panagram(sentence2))

## v1 problem 4 -------------------------------------------------------------------------------------------------------------
def reverse_string(s):
    return s[::-1]

string = "hello"
print(reverse_string(string))

## v1 problem 5 -------------------------------------------------------------------------------------------------------------
def first_unique_char(s):
    char_count = {}
    
    for char in s:
        if char in char_count:
            char_count[char] += 1
        else:
            char_count[char] = 1
            
    for char in s:
        if char_count[char] == 1:
            return char
            
    return None

string = "swiss"
print(first_unique_char(string))

## v1 problem 6 -------------------------------------------------------------------------------------------------------------
def min_distance(words, word1, word2):
    min_dist = float('inf')
    index1, index2 = -1, -1
    
    for i, word in enumerate(words):
        if word == word1:
            index1 = i
            if index2 != -1:
                min_dist = min(min_dist, index1 - index2)
        elif word == word2:
            index2 = i
            if index1 != -1:
                min_dist = min(min_dist, index2 - index1)
                
    return min_dist

words = ["the", "quick", "brown", "fox", "jumped", "the"]
print(min_distance(words, "quick", "jumped"))
print(min_distance(words, "the", "jumped"))

## v2 problem 1 ----------------------------------------------------------------------------------------------------------
def match_made(dictionary):
    for key, value in dictionary.items():
        print( f"{key} and {value} are a perfect match.")

matches = {
    "peanut butter": "jelly",
    "spongebob": "patrick",
    "ash": "pikachu",
}

match_made(matches)

## v2 problem 2 ----------------------------------------------------------------------------------------------------------
def remove_char(s, n):
    