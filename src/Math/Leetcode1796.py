class Solution:
    def secondHighest(self, s: str) -> int:
        lg=-1
        sl=-1
        for d in s:
            if d.isdigit():
                found=int(d)
                if found>lg:
                    sl=lg
                    lg=found
                elif sl < found <lg:
                    sl=found
        return sl
        