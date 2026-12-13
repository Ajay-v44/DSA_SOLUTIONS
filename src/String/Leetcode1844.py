class Solution:
    def replaceDigits(self, s: str) -> str:
        d =  {c:i  for i, c in enumerate('abcdefghijklmnopqrstuvwxyz')}
        d2 =  {i:c  for i, c in enumerate('abcdefghijklmnopqrstuvwxyz')}
        new_str=""
        for i in range(1,len(s),2):
            new_str+=s[i-1]
            new_str+=d2[d[s[i-1]]+int(s[i])]
        if len(s)%2==0:
            return new_str
        return new_str+s[-1]