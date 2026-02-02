words = ["hi", "", "hello", "", "bye"]
i = 0

while i < len(words):
    if words[i] == "":
        i += 1
        continue
    print(words[i])
    i += 1
