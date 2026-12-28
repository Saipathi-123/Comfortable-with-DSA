class Solution(object):
    def myPow(self, x, n):
        """
        :type x: float
        :type n: int
        :rtype: float
        """
        if n == 0:
            return 1.0
        
        # Handle negative exponents: x^(-n) = (1/x)^n
        if n < 0:
            return 1.0 / self.myPow(x, -n)
        
        # Recursive step: compute half power once
        half = self.myPow(x, n // 2)
        
        if n % 2 == 0:
            return half * half
        else:
            return half * half * x

    