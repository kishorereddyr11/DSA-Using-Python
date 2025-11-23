#User function Template for python3
class Solution:
    def armstrongNumber (self, n):
        # code here 
        def order(n):
            count = 0
            while n != 0:
                count += 1
                n = n // 10
            return count
        
        p = order(n)
        help = n
        sum = 0
        while n != 0:
            digit = n % 10
            sum += digit ** p
            n = n // 10
        return sum == help