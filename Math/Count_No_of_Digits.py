"""
Problem Statement: Given an integer N, return the number of digits in N.

Examples
Example 1:
Input:N = 12345
Output:5
Explanation:  The number 12345 has 5 digits.
                        
Example 2:
Input:N = 7789              
Output: 4
Explanation: The number 7789 has 4 digits. 
"""
import math
def count2(n):
    count = int(math.log10(n)+1)
    return count
def count1(n):
    count = 0
    while n > 0:
        count += 1
        n = n//10
    return count
print(count1(00))
print(count2(1000))