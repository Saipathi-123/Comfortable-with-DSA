class Solution(object):
    def largestOddNumber(self,s):
        num=int(s)
        while num:
            last=num%10
            if last%2==1:
                return str(num)
            num=num//10
        return ""