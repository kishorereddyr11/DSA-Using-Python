class Solution:
    def gcd(self, a, b):
        # code here
        if a == 0:
            return b
        else:
            return self.gcd(b%a,a)