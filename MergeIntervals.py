def merge_interval(intervals: list[list[int]])->list[list[int]]:
    intervals.sort(key=lambda i: i[0])
    output: list[int] = [intervals[0]] 
    for start,end in intervals[1:]:
        lastEnd = output[-1][1]
        
        if start <= lastEnd:
            output[-1][1] = max(lastEnd,end)
        else:
            output.append([start,end])
    return output
   
intervals = [[1,3],[2,7],[7,11],[12,18]]
print(merge_interval(intervals))