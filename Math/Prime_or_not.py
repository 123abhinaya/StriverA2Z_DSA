"""
Problem Statement: Given an integer N, check whether it is prime or not. A prime number is a number that is only divisible by 1 and itself and the total number of divisors is 2..

Examples

Example 1:
Input:N = 2
               
Output:True
                
Explanation: 2 is a prime number because it has two divisors: 1 and 2 (the number itself).
                                        
Example 2:
Input:N =10                
                
Output: False
                
Explanation: 10 is not prime, it is a composite number because it has 4 divisors: 1, 2, 5 and 10. 
"""
import math
def divisor(n):
    arr = []
    for i in range(1,int(math.sqrt(n)+1)):
        if n % i == 0:
            arr.append(i)
            if i != n//i:
                arr.append(n//i)
    return arr
def prime(n):
    return len(divisor(n)) == 2
print(prime(21))