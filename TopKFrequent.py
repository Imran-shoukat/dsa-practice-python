def Top_k_Frequent(nums:list[int])->list[int]:
    freq: list[list[int]] = [[] for i in range(len(nums)+1)]
    count: dict[int,int]= {} #num:count
    for n in nums:
        count[n] = 1+count.get(n,0)
    for n,c in count.items():
         freq[c].append(n)
    res = []
    for n in range(len(freq)-1,-1,-1):
         for i in freq[n]:
             res.append(i)
    return res
l = [1,1,1,2,3,4,5,5,5]
print(Top_k_Frequent(l))
         