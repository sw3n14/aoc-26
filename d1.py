def template_lines(path): 
    file=open(path,"r")
    f=[]
    for line in file:
        line=line.strip("\n")
        f.append(line)
    file.close()
    return f

def part1():
    ids=template_lines("input.txt")
    ids=[int(i) for i in ids]
    ids_count = list(set(ids))
    storage={}

    for id_count in ids_count:
        count=ids.count(id_count)
        storage.update({id_count:count})
    
    res=1
    for j in range(3):
        max_id=max(storage, key=storage.get)
        res=res*max_id
        del storage[max_id]

    return res

def part2():
    ids=template_lines("input.txt")
    ids=[int(i) for i in ids]
    ids_count = list(set(ids))
    storage={}

    for id_count in ids_count:
        count=ids.count(id_count)
        storage.update({id_count:count})
    
    res=1
    for j in range(3):
        min_id=min(storage, key=storage.get)
        res=res*min_id
        del storage[min_id]

    return res

print(part2())


