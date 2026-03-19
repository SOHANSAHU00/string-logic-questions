#write a programme to print all substring without using slicing.
s='abcba'

for si in range(0,len(s)):
    for ei in range(si+1,len(s)+1):
        word=''
        for ind in range(si,ei):
            word+=s[ind]
        print(word)

