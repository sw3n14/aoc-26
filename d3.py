def template_lines(path): 
    file=open(path,"r")
    f=[]
    for line in file:
        line=line.strip("\n")
        a=[]
        for char in line:
                a.append(char)
                
        f.append(a)
    file.close()
    return f



def part1():
    grid=template_lines("input3.txt")
    c=0
    for i in range(len(grid)):
        for j in range(len(grid[i])):
            if grid[i][j]=="#":
                for k in range(j+1,len(grid[i])):
                    if i+k-j<len(grid) and grid[i][k]=="#" and grid[i+k-j][j]=="#" and grid[i+k-j][k]=="#":
                         c+=1
    return c
                                    


def part2():
    grid=template_lines("input3.txt")
    c=0
    
    for i in range(len(grid)):
        for j in range(len(grid[i])):
            if grid[i][j]=="#":
               
                for k in range(i+1,len(grid)):
                    for l in range(len(grid[k])):
                        
                        if grid[i][j]=="#" and grid[k][l]=="#":
                                
                            disx=l-j
                            disy=i-k
                            
                            try: 
                                a=grid[i+disx][j+disy]
                                if a=="#" and i+disx>=0 and j+disy>=0:
                                    
                                    try: 
                                        b=grid[k+disx][l+disy]
                                        if b=="#" and k+disx>=0 and l+disy>=0:
                                           
                                            check=[i+disx,k,i,k+disx]
                                            if i==min(check): 
                                                c+=1
                                    
                                    except IndexError:
                                        pass
                                    
                            except IndexError:
                                pass


                    
    return c

print(part1())
