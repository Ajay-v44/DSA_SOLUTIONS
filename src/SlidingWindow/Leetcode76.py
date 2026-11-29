class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if not s or not t:
            return ""

        need = {}
        for ch in t:
            need[ch] = need.get(ch, 0) + 1

        window = {}
        needed = len(need)
        formed = 0

        l, r = -1, -1
        min_len = float("inf")
        cl = 0

        for cr, ch in enumerate(s):
            window[ch] = window.get(ch, 0) + 1

            if ch in need and window[ch] == need[ch]:
                formed += 1

            while formed == needed:
                if cr - cl + 1 < min_len:
                    min_len = cr - cl + 1
                    l = cl
                    r = cr

                left_ch = s[cl]
                window[left_ch] -= 1
                if left_ch in need and window[left_ch] < need[left_ch]:
                    formed -= 1
                cl += 1

        return "" if l == -1 else s[l : r + 1]