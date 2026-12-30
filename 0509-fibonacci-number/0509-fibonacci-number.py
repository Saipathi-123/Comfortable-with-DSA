class Solution(object):
    def fib(self, n):
        """
        :type n: int
        :rtype: int
        """
        if n <= 1:
            return n
            
        # Recursive step: two branches per call
        return self.fib(n - 1) + self.fib(n - 2)
