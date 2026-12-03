from itertools import permutations


def template_lines(path,div="\n"): 
    file=open(path,"r")
    f=[]
    for line in file:
        line.strip("\n")
        #line.strip(div)
        f.append(line)
    file.close()
    return f

def part1():
    file=template_lines("input2.txt")
    return func(file[0])
    

def part2():
    file=template_lines("input2.txt")
    comp={
    "r":0,
    "o":0,
    "y":0,
    "g":0,
    "b":0,
    "v":0}


    order=["r","v",]
    #start=file[0][0]
    start="roygbv"
    permutation = ["".join(p) for p in permutations(start)]


    b=[]
    for element in file[0]:
        comp.update({element:comp[element]+1})
    print(comp)
    
    for per in permutation:
        s=""
        for a in per:
            s=s+(a*comp[a])
    
           # print(s)

    
            d=func(s)
            b.append(d)
    
    return max(b)

def func(file):
    
    
    comp="roygbv"
    d=0
    prev=0
    #file=file[0].split("")
    for element in file:
        i=comp.index(element)
        if prev>=i:
            d+=(6-prev)+i
        else: d+=i-prev
        prev=i
    return d


print(part2())