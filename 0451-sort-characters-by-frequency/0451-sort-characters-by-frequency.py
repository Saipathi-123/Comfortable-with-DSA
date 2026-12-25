class Solution(object):
    def frequencySort(self, s):
        """
        :type s: str
        :rtype: str
        """
        t=set(s)
        l=[]
        for i in t:
            x=i*s.count(i)
            l.append(x)
        return ''.join(sorted(l,key=len,reverse=True))
       
        
            