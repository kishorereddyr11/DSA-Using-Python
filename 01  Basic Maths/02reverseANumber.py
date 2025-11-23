class Solution:
    def reverse(self, x: int) -> int:
        n = x
        if x < 0 :
            n = abs(x)
        rev = 0
        while n != 0:
            digit = n % 10
            rev = rev * 10 + digit
            n = n // 10
            if rev > 2**31 - 1:
                return 0
        if x < 0:
            return -1 * rev
        else :
            return rev
        