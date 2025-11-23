class Solution:
    def isPalindrome(self, x: int) -> bool:
        n = abs(x)
        rev = 0
        while n != 0:
            digit = n % 10
            rev = rev * 10 + digit
            n = n // 10
            if rev > 2 ** 31 - 1:
                return False
        return rev == x