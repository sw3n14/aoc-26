def template_lines(path): 
    file=open(path,"r")
    f=[]
    for line in file:
        line=line.strip("\n")
        f.append(line)
    file.close()
    return f


def template_lines_2(path): 
    file=open(path,"r")
    f=[]
    for line in file:
        line=line.strip("\n")
        for element in line:
            f.append(element)
    file.close()
    return f



def part1():
    codes=template_lines("input4.txt")
    c=0
    for code in codes:

        for instruction_length in range(1,len(code)+1):

            split_points = [split for split in range(0, len(code), instruction_length)]
            parts = [code[ind:ind + instruction_length] for ind in split_points]
            parts[len(parts)-1] = parts[len(parts)-1].ljust(len(parts[0]),"?")

            parts=[list(part_str) for part_str in parts]

            for l in range(len(parts)):
                for j in range(len(parts)):
                    for k in range(len(parts[j])):
                        if parts[j][k]=="?":
                            parts[j][k]=parts[l][k]
            
            
            parts=["".join(part_list) for part_list in parts]

            if len(set(parts)) == 1:
                c+=instruction_length
                break
    return c


                
def part2():
    code=template_lines_2("input4.txt")
    code="".join(code)

    c=0
  
    for instruction_length in range(1,len(code)+1):

            split_points = [split for split in range(0, len(code), instruction_length)]
            parts = [code[ind:ind + instruction_length] for ind in split_points]
            parts[len(parts)-1] = parts[len(parts)-1].ljust(len(parts[0]),"?")

            parts=[list(part_str) for part_str in parts]

            for l in range(len(parts)):
                for j in range(len(parts)):
                    for k in range(len(parts[j])):
                        if parts[j][k]=="?":
                            parts[j][k]=parts[l][k]
            

            parts=["".join(part_list) for part_list in parts]

            if len(set(parts)) == 1:
                c+=instruction_length
                break
            
    return c


                
                
                    


print(part1())