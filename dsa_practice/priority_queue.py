import heapq

hospital = []

#lower number = first priority
heapq.heappush(hospital,(3,"broken finger"))
heapq.heappush(hospital,(1,"heart attack"))
heapq.heappush(hospital,(2,"high fever"))
print(hospital)
print(heapq.heappop(hospital))
heapq.heapify(hospital)
print("hopital after heapify= ",hospital)