#write a programme to print split of a given string (without using split())
s='hello abcd hi efgh'
l=[ ]
word=''
for ch in s:
    if ch==' ':
        l=l+[word]
        word=''
    else:
        word+=ch
l=l+[word]
print(l)
