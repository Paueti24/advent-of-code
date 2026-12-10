from collections import defaultdict
import math
import re


input = "qsjdpkmv"
example = "abcde"
mini_example = "abc"

def solve(s,start=1457,length=16):
    i = 0
    while len(s) < start + length - 1:
        s = s + s[i:i+i+1][::-1]
        i += 1
    print(s[start-1:start+length-1])

def is_palindrome(s):
    return all(s[i] == s[-i-1] for i in range(len(s) // 2))

def solve2(s,start=1457,length=16,substring='edebcaac'):
    #start += 100000000000000
    i = 1
    last_found = 0
    """
    p_set = set()
    hits = {}
    n_hits = 0
    """
    while len(s) < start + length - 1:
        piece = s[i-1:i-1+i][::-1]
        """
        p = s[i:i+20]
        if not p in p_set:
            p_set.add(p)
        else:
            hits[p] = hits.get(p,0) +1
            n_hits += 1
            if n_hits > i*0.8:
                print(hits)
                break
        
        if i <= 100:
            print(f"{i}: ({len(s)}). {piece[0:6]}")
        """
        if substring in piece:
            index = len(s) + piece.index(substring)+1
            print(f"found: {index} ({index-last_found})")
            last_found = index
        s = s + piece
        if i > 5000:
            print("Broke")
            break
        i += 1
    print(s[start-1:start+length-1])
    #print(len(p_set))
    print(f"i: {i}")
    indices = [m.start() for m in re.finditer(substring, s)]
    def inv(x):
        try:
            return (-1+math.sqrt(1+8*(x-153)))/2
        except:
            return 0
    print(indices)
    print(list(map(inv, indices)))

#solve(mini_example,1,20)
#solve2(mini_example, 100000000, 2)
solve2(example, 9523,substring='bcaaccdebcdeaccd')
#solve2(input,10000, substring='dqvmkpsjqvmkdpsj')
print()
solve(example,1,100)