s='hello abcd hi efgh'
l=[ ]
word=''
for ch in s:
    if ch==' ':
        l=l+[word]
        word=''
    else:
        word=ch+word
l=l+[word]
print(l)
