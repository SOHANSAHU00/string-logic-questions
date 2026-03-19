s='a quick brown fox jumps over the lazy dog'
for val in range(ord('a'),ord('z')+1):
    if chr(val) not in s:
        print('not panagram')
        break
else:
    print('palagram')
        
