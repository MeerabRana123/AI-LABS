# This uses Python's slice notation to reverse the string.
word = input("Enter a word: ")

print(word[::-1]) 
#means: Take the whole string , but move backward by 1

# The [::-1] means start at the end of the string and end at position 0, 
# moving with the step -1 (which means one step backwards).