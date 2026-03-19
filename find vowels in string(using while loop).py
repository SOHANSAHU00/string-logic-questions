#find the vowels from a string(using while loop)-
s='engineering'
vowel='aeiouAEIOU'
res=' '
indx=0
while indx<len(s):
    if s[indx] in vowel:
        res+=s[indx]
    indx+=1
print(res)
