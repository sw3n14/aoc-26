
def template_lines(path,div="\n"): 
    file=open(path,"r")
    f=[]
    for line in file:
        line=line.strip("\n")
        line=line.split(": ")
        f.append(line[1])
    file.close()
    return f

def part1():
    file=template_lines("input8.txt")
    print(file)
    r=file[0]

    c=0
    while len(r)<(int((int(file[1])+int(file[2]))/len(file[0]))+3000):
        add=r[c:c+c+1]
        add=add[::-1]
        r=r+add
        c+=1
    
    password=r[(int(file[1]))-1:(int(file[1])+int(file[2]))-1]
    return password


print(part1())