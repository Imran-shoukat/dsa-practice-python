def sieve_of_eratosthenes(num):
        sieve = [True]*(num+1)
        sieve[0]=sieve[1]=False
        p = 2
        while p*p <= num: 
           if sieve[p]:
                for j in range(p*p,num,p):
                    sieve[j] = False
           p+=1
        return [i for i in range(num) if sieve[i]]
        
print(sieve_of_eratosthenes(25))