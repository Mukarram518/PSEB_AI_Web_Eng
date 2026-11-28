def merge_unique(list1,list2):
    merge_unique_list=[]
    for item in list1:
        if item not in merge_unique_list:
            merge_unique_list.append(item)
    for item in list2:
        if item not in merge_unique_list:
            merge_unique_list.append(item)
    return sorted(merge_unique_list)


print(merge_unique([3,1,5],[5,2,1]))