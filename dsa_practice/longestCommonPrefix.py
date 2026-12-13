def longest_common_prefix(strs: list[str])->str:
    res = ""
    for i in range(len(strs[0])):
        for s in strs:
            if i == len(s) or s[i] != strs[0][i]:
                return res
        res+=strs[0][i]
    return res
strs = ["flow","flw","la"]
print(longest_common_prefix(strs))