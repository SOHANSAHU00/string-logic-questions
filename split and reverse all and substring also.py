s='hello abcd hi efgh'
l=[ ]
word=''
for ch in s:
    if ch==' ':
        l=[word]+l
        word=''
    else:
        word=ch+word
l=[word]+l
print(l)
