s1='listen'
s2='silent'
if len(s1)==len(s2):
    for ch in s1:
        if ch not in s2 and (s1.count(ch))!=s2.count(ch):
            print('Not anagram')
            break
    else:
        print('Anagram')
else:
        print('Not Anagram')
