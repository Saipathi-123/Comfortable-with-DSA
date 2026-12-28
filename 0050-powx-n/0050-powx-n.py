class Solution(object):
    def myPow(self, x, n):
        """
        :type x: float
        :type n: int
        :rtype: float
        """
        is_negative = n < 0
        n = abs(n)
        
        res = 1.0
        while n > 0:
            if n % 2 == 1:
                res *= x
            n //= 2
            if n > 0:
                x *= x
                
        return 1.0 / res if is_negative else res
