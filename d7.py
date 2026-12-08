def template_lines(path,div="/n"): 
    file=open(path,"r")
    f=[]
    shovel_index=""
    x_index=0
    i=0
    for line in file:
        line=line.strip("\n")
        line=line.split(div)
        if line[0]=='SHOVEL': shovel_index=i
        if line[0]=='PJ': x_index=i
        f.append(line)
        i+=1
    file.close()
    return f,shovel_index,x_index

def part2():
    instructions=template_lines("input7.txt"," ")[0]
    #shovel_index=template_lines("input7.txt"," ")[1]
    x_index=template_lines("input7.txt"," ")[2]
    print(x_index)
    print(get_position2(instructions,instructions[x_index]))

def part1():
    instructions=template_lines("input7.txt"," ")[0]
    shovel_index=template_lines("input7.txt"," ")[1]
    print(get_position(instructions,instructions[shovel_index]))

   # print(instructions)

def get_position(instructions,point):
    p=[]
    for position in instructions:
        p.append(position[0])


    if point[2]=="at": 
        point=point[3].split(",")
        point=[int(p) for p in point]
        return point
    elif point[3]=="from":
        add=point[2].split(",")
        add=[int(p) for p in add]
        #print(p.index)
        origin=get_position(instructions,instructions[p.index(point[4])])
       # add=[int(p) for p in add]
        point=[int(origin[i])+add[i] for i in range(len(origin))]
        print(point)
        return point
    elif point[2]=="between":
        point1=get_position(instructions,instructions[p.index(point[3])])
        point2=get_position(instructions,instructions[p.index(point[5])])
        point=[int((point1[i]+point2[i])/2) for i in range(len(point1))]
        return point


def get_position2(instructions,point):
     p=[]
     for position in instructions:
        p.append(position[0])
    

    

     if point[2]=="at": 
        point=point[3].split(",")
        point=[int(p) for p in point]
        return point
     elif point[3]=="from":
        add=point[2].split(",")
        add=[int(p) for p in add]
        #print(p.index)
        if point[4] in p:
            origin=get_position(instructions,instructions[p.index(point[4])])
        else:
            instructions.append([point[4],point[1],-point[2],-point[3],point[0]])
       # add=[int(p) for p in add]
        point=[int(origin[i])+add[i] for i in range(len(origin))]
        print(point)
        return point
     elif point[2]=="between":
        point1=get_position(instructions,instructions[p.index(point[3])])
        point2=get_position(instructions,instructions[p.index(point[5])])
        point=[int((point1[i]+point2[i])/2) for i in range(len(point1))]
        return point
   # else:
        #instructions.append([point[4],point[1],-point[2],-point[3],point[0]])


        


print(part2())