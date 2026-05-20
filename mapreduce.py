text = input("Enter the sentence: ")

words = text.split()

for word in set(words):
    print(word, ": ", words.count(word))