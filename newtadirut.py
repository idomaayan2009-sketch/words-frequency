import sys

filename = "text.txt"
    
with open("text.txt", "r", encoding="utf-8") as file:
    text = file.read()

words = text.split()


counter = {}

for word in words:
    word = word.lower()
    counter[word] = 0

for word in words:
    word = word.lower()
    counter[word] = counter[word] + 1

sorted_words = sorted(counter.items(), key=lambda x: x[1], reverse=True)
print(sorted_words)

n = int(sys.argv[1])

for i in range (n):
    print (sorted_words[i])
