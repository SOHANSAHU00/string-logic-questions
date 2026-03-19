#write a progreamme to print a substring from a given string.(using slicing)
s='abcde'
for si in range(0,len(s)):
    for ei in range(si+1,len(s)+1):
        print(s[si:ei])
