'''
write a python program using filter() to extract all prime numbers from the list [2,3,4,5,6,7,8,9,10]
'''
def is_prime(n):
    ''' will tell prime or not'''
    if n < 2:
        return False
    for i in range(2, n):
        if n % i == 0:
            return False
    return True

n = [2, 3, 4, 5, 6, 7, 8, 9, 10]

prime_numbers = list(filter(is_prime, n))

print("Prime numbers are : ", prime_numbers)