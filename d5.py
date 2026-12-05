def template_div(path,div):
    file=open(path,"r")
    a=[]
    for line in file:
        line=line.replace("]","")
        line=line.replace("[","")
        
        line=line.split(div)
        a=line
    return a

def part1():
    file=template_div("input5.txt"," ")

    nums=[]
    instructions=[]
    for element in file:
        if len(element)==1:
            nums.append(element)
        else: instructions.append(element)
    
    ins_comb=[]

    for ins3 in file:
        ins_comb.append([ins3])
        for ins1 in file:
            ins_comb.append([ins3,ins1])
            for ins2 in file:
                ins_comb.append([ins3,ins1,ins2])

    numbers=[]
    for comb in ins_comb:
        n="0"
        
        for i in range(len(comb)):
            if len(comb[i])==1:
                if n=="0":
                    n=comb[i]
                else:
                    n+=comb[i]
            
            elif comb[i]=="oct":
                n=oct(int(n))[2:]

            elif comb[i]=="bksp":
                if len(n)==1:
                    n="0"
                else: 
                    n=n[0:len(n)-1]
            
            elif "->" in comb[i]:
                n=n.replace(comb[i][0],comb[i][3])
            
            elif comb[i][0]=="/": n=str(int(int(n)/int(comb[i][1])))

            elif comb[i][0]=="*": n=str(int(n)*int(comb[i][1]))
        
        numbers.append(n)
    
    
    numbers=set(numbers)
    

    numbers=[int(n) for n in numbers]
    numbers.sort()
    print(numbers)
    return sum(numbers)

def part2():
    file=template_div("input5.txt"," ")
    num=["0"]
    rem1=0
    rem2=1

    while rem1!=rem2:
        for instruction in file:
            
            for element in num:
                if len(element)<5:
                    a=(comb(element,instruction))

                    if a not in num:
                        num.append(a)
                
        
        b=[]
        for n in num:
            if len(n)<5:
                n=int(n)
                b.append(n)
            
        rem2=rem1
        rem1=sum(b)
    return rem1


    
    



def comb(start,comb):
            
    
            n=start
        
        
            if len(comb)==1:
                if n=="0":
                    n=comb
                else:
                    n+=comb
            
            elif comb=="oct":
                n=oct(int(n))[2:]

            elif comb=="bksp":
                if len(n)==1:
                    n="0"
                else: 
                    n=n[0:len(n)-1]
            
            elif "->" in comb:
                n=n.replace(comb[0],comb[3])
            
            elif comb[0]=="/": n=str(int(int(n)/int(comb[1])))

            elif comb[0]=="*": n=str(int(n)*int(comb[1]))
        
        
    
    
            return n
    





print(part2())