words = ["banana", "fig", "watermelon", "kiwi", "apple", "pineapple"]

sorted_words = sorted(words, key=lambda w: (len(w), w))
print(sorted_words)

