
word1=input("enter word1:")
word2=input("enter word2:")

word1 = word1.replace("","").lower()
word2 = word2.replace("","").lower()

if sorted(word1) == sorted(word2):
    print("These strings are in anagram")

else:
    print("These strings are not in anagram")


# Output
# enter word1:EARTH
# enter word2:heart
# These strings are in anagram

# enter word1:hello
# enter word2:children
# These strings are not in anagram
