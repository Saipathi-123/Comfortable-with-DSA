class Solution(object):
    def frequencySort(self, s):
        """
        :type s: str
        :rtype: str
        """
        freq=Counter(s)
        sorted_chars=sorted(freq.items(),key=lambda x:x[1],reverse=True)
        res=[ch*count for ch,count in sorted_chars]
        return "".join(res)
        