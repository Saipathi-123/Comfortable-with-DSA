class Solution(object):
    def largestOddNumber(self, s):
        """
        :type num: str
        :rtype: str
        """
        end=-1
        for i in range(len(s)-1,-1,-1):
            if int(s[i])%2==1:
                end=i
                break
        if end==-1:
            return ""
        start=0
        while start<end and s[start]=='0':
            start+=1
        return s[start:end+1]
        