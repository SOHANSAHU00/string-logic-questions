#find the vowels from a string(using for loop)-
s='engineering'
res=' '
vowel='aeiouAEIOU'
for ch in s:
    if ch in vowel:
        res+=ch
print(res)
