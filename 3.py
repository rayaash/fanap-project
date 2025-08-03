def isPrime(num):
    divisors = []
    #finding the divisors of a number except for 1 and the number itself 
    for randomNum in range(2,num):
        if num % randomNum == 0:
            divisors.append(randomNum)
    #if there are no divisors with the given condition the number is prime (checking to see if the divisors array is empty)
    if not divisors:
        return True
    return False
#test
print(isPrime(7)) #prime number
print(isPrime(10)) #non-prime number