def match_words(words):
    count = 0
    for word in words:
        if len(word) > 1 and word[0] == word[-1]:
           count += 1
           print(word)
    return count

words = ['abc','cfc','xyz','aba','1221']
print("count:", match_words(words))