from collections import Counter
n = int(input())
shoe_sizes = list(map(int, input().split(" ")))
sizes_in_shop= Counter(shoe_sizes)
total_customers = int(input())
total_earn = 0
for i in range(total_customers):
    shoes_sold = list(map(int, input().split(" ")))

    #check if size exist in shop
    if sizes_in_shop[shoes_sold[0]] != 0:

        total_earn += shoes_sold[1]
        sizes_in_shop[shoes_sold[0]] -= 1

    else:
        pass
print(total_earn)
