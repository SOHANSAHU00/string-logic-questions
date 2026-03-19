s='madam'
ind=0
while ind<len(s):
    if s[ind]!=s[-ind-1]:
        print('not palindrome')
        break
    ind+=1
else:
    print('palindrome')
    
