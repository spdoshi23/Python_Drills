words = ["Python", "java", "C++", "javascript", "Go", "python", "Ruby"]
sorted_words = sorted(words, key=lambda w: (len(w), w.lower()))
print(sorted_words)