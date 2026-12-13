from collections import defaultdict
def group_anagram(strs: list[str])->list[list[str]]:
    res = defaultdict(list)
    for s in strs:
        count = [0]*26
        for c in s:
            count[ord(c)-ord("a")] +=1
        res[str(count)].append(s)
    return res.values()
strs = ["tan","nat","bat","tab","ant","bus"]
print(group_anagram(strs))

 