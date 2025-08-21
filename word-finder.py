results: list[str] = []

words = [
    word.strip()
    for word in open(
        "wordlist-it-merged-280000_parole-words_italian.win.txt"
    ).readlines()
]

for word in words:
    if len(word) == 8:
        splitted = [(word[0:i], word[i:8]) for i in range(2, 7)]
        if any(["ol" in substr[0] and "ri" in substr[1] for substr in splitted]):
            results.append(word)

print(len(words))
print(results)
print(len(results))

with open("results.txt", "w") as results_file:
    results_file.writelines([word + "\n" for word in results])
