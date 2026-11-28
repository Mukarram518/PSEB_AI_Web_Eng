def chunk_list(items,size):
    for i in range(0,len(items),size):
        yield items[i:i+size]

print(list(chunk_list([1,2,3,4,5,6,7],3)))