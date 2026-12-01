
def template_lines(path,div="\n"): 
    file=open(path,"r")
    f=[]
    for line in file:
        line.strip("\n")
        #line.strip(div)
        f.append(line)
    file.close()
    return f

def template_div(path,div):
    file=open(path,"r")
    a=[]
    for line in file:
        line=line.split(div)
        a.append(line)
    return a


