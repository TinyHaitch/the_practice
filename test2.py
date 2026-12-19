words = ["cat", "elephant", "dog", "hippo"]
longest = ""
for w in words:
    if len(w) > len(longest):
        longest = w
print(longest)


words = ["dog", "cat", "pig"]
longest = ""
for w in words:
    if len(w) > len(longest):
        longest = w
print(longest)
