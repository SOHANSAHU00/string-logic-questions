#write a programme to print sub-palindrome from a string.
s='abcba'
l=[]
for si in range(0,len(s)):
    for ei in range(si+1,len(s)+1):
        word=''
        for ind in range(si,ei):
            word+=s[ind]
        if word==word[::-1]:
            l.append(word)
max_len=0
max_word=''
for ele in l:
    if len(ele)>max_len:
        max_len=len(ele)
        max_word=ele
print(max_len)
print(max_word)
