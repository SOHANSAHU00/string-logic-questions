s='abcdefghijklmnopqrstuvwxyz'
target=2
for ind in range(0,len(s),target):
    print(s[ind:ind+target])
