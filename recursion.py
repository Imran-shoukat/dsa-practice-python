def eat_mangoes(count):
    if count == 0: #base case
        print("hands are empty")
        return
    else:#recursive case
        print(f"eating {count} mangoes")
        eat_mangoes(count - 1)
#eat_mangoes(3)

def factorial(n):
    if n == 0:
        return 1
    else:
        return n * factorial(n-1)

#print(factorial(5))

