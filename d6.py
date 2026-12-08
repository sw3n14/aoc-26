
import itertools
def template_lines(path,div="\n"): 
    file=open(path,"r")
    f=[]
    edges=[]
    for line in file:
        
        line=line.strip("\n")
        con=line.split("-")
        con2=con[1].split(",")
        
        for element in con2:
            l1=[int(con[0]),int(element)]
            l2=[int(element),int(con[0])]
            f.append(l1)
            f.append(l2)
            edges.append(int(con[0]))
            edges.append(int(element))
    corners=[]
    for i in set(edges):
        if edges.count(i)==2:
            corners.append(i)
    file.close()
    return f,edges,corners

def part1():
    connections=template_lines("input6.txt")[0]
    nodes=template_lines("input6.txt")[1]
    corners=template_lines("input6.txt")[2]
    
    for node in nodes:
        print(node)
        d=[]
        for corner in corners:
            d.append(get_distance(connections,corner,node,max(nodes)+1))
        if len(list(set(d)))==1:
            return node

def part2():
    connections=template_lines("input6.txt")[0]
    nodes=template_lines("input6.txt")[1]
    corners=template_lines("input6.txt")[2]
    d1=get_distance(connections,1,2026,max(nodes)+1)
    d2=get_distance(connections,2,2026,max(nodes)+1)
    d3=get_distance(connections,3,2026,max(nodes)+1)
    
    combs=[combos(d1),combos(d2),combos(d3)]
    pos=[]
    count=0
    for c in combs:
        print("x")
        
        
        pos_s=[]
        for d in c:
            start=[(47,30),(29,59),(56,35)]
            
            for ins in d:
                if ins=="x_neg":
                    start[count]=(start[count][0]-1,start[count][1])

                elif ins=="x_pos":
                    start[count]=(start[count][0]+1,start[count][1])
                elif ins=="y_neg":
                    start[count]=(start[count][0],start[count][1]-1)
                elif ins=="y_pos":
                    start[count]=(start[count][0],start[count][1]+1)
                
                pos_s.append(start[count])
            
        pos.append(pos_s)
        count+=1
    t=[]
    for element in pos[0]:
        if element in pos[1] and element in pos[2]:
            t.append(element)

    return set(t) 



def combos(length):
    a=["x_neg","x_pos","y_neg","y_pos"]
    return list(itertools.combinations_with_replacement(a,length))



def get_distance(connections,start,end,l):
    markiert=[]
    q=[]
    rem=[]
    for k in range(l):
        rem.append(0)
    q.append(start)
    markiert.append(start)
    while len(q)>0:
        
        if q[0]==end: 

            return rem[end]

        for c in connections:
            if c[0]==q[0] and c[1] not in markiert and c[1] not in q:
                    q.append(c[1])
                    markiert.append(c[0])
                    rem[c[1]]=rem[q[0]]+1

            elif c[1]==q[0] and c[0] not in markiert and c[1] not in q:
                    q.append(c[0])
                    markiert.append(c[1])
                    rem[c[0]]=rem[q[0]]+1
            
        q=q[1:]


    

    
    
    










print(part2())
#print(base_convert(32,4))
