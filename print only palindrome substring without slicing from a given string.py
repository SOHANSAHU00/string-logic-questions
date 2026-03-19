#write a programme to print palindrome substring without using slicing.
s='abcba'
for si in range(0,len(s)):
    for ei in range(si+1,len(s)+1):
        word=''
        for ind in range(si,ei):
            word+=s[ind]
        res=''
        for ch in word:
            res=ch+res
        if word==res:
            print(word)
            
