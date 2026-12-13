todays_order = ["biryani","dosa","biryani","burger",
                "dosa","biryani","burger","dosa","biryani"
                ]
def count_orders(orders):
    freq = {}
    for dish in orders:
        if dish in freq:
            freq[dish] += 1
        else:
            freq[dish] = 1
    return freq
print(count_orders(todays_order))
