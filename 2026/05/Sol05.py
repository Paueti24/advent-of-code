from itertools import *
from functools import lru_cache
input = "[1->9] [*6] [6] [*9] [oct] [3] [bksp] [0->9] [/2]"
example = "[9] [*9] [/2] [1->9] [oct] [bksp]" 

@lru_cache(maxsize=8192)
def doOp(op,x):
    # Number
    if len(op) == 3 and op[1].isdigit():
        if x == 0:
            return op[1]
        return x + op[1]
    # Mult
    elif op[1] == '*':
        return str(int(x) * int(op[2]))
    # Div
    elif op[1] == '/':
        return str(int(x) // int(op[2]))
    # Replace
    elif op[3] == '>':
        newX = []
        for i in range(len(x)):
            if x[i] == op[1]:
                newX.append(op[4])
            else:
                newX.append(x[i])
        return "".join(newX)
    # Oct
    elif op == "[oct]":
        return format(int(x), "o")
    # Bksp
    elif op == "[bksp]":
        if len(x) == 1:
            return x
        return x[0:len(x)-1]
    print("Error")
    return None

def doOp2(op,x):
    newX = doOp(op,x)
    if len(newX) > 4:
        return x
    return newX

def solve(s):
    s = s.split(" ")
    n = len(s)
    nums = set()
    for l in range(1,3+1):
        per = product(range(n), repeat=l)
        for p in per:
            x = '0'
            for i in range(len(p)):
                x = doOp(s[p[i]], x)
            #print(x)
            nums.add(int(x))
        #print(l, nums)

    #print(nums)
    total = sum(nums)
    print(total)

def solve2(s):
    s = s.split(" ")
    n = len(s)
    nums = set()
    lastSet = {0}
    for l in range(1,1000+1):
        thisSet = set()
        for op in range(n):
            for x in lastSet:
                x = doOp2(s[op], str(x))
                #print(x)
                thisSet.add(int(x))
        print(l, sum(nums))
        if thisSet == lastSet:
            print("Same set")
            break
        lastSet = thisSet
        nums = nums | thisSet

    #print(nums)
    total = sum(nums)
    print(total)


solve(example)
solve(input)
solve2(example)
solve2(input)