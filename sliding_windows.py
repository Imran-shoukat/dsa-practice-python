""""
(11/02/2026)

"""
def sliding_windows(arr,window_size):
    """
    New total = prev_total - left_number + right_number
    left_number = first number in previous window
    right_number = current number in loop variable
    """
    current_total = sum(arr[0:window_size])
    best_total = current_total
    print(f"Window 1 {arr[0:window_size]}= {current_total}")
    for i in range(window_size,len(arr)):
        left_number = arr[i-window_size]
        right_number = arr[i]
        current_total = best_total-left_number + right_number
        window = arr[i-window_size:i]
        print(f"Window 2 {arr[0:window_size]}= {current_total}")
        if current_total > best_total:
            best_total = current_total
    return best_total

s = [2,4,6,1,7,3,5]
print(sliding_windows(s,4))
