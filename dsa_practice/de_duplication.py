signups = ["ravi@gmail.com","ravi@gmail.com","priya@gmail.com",
           "ali@gmail.com","shehla@gmail.com","priya@gmail.com",
            "shehla@gmail.com"]
def remove_dup(emails):
    seen = set()
    unique = []
    for email in emails:
        if email in seen:
            continue
        else:
            unique.append(email)
            seen.add(email)
    return unique
print(remove_dup(signups))
