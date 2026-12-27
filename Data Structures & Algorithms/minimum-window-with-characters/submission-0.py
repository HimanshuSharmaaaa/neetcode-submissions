from collections import Counter
class Solution:
    def minWindow(self, s: str, t: str) -> str:
       

        need=Counter(t)
        missing = len(t)
        l = 0
        best_len = len(s)+1
        best_start = 0

        for r, ch in enumerate(s):
          if need[ch] > 0:
           missing -= 1
          need[ch] -= 1
        
          while missing==0:
            if r-l+1 < best_len:
                best_len = r-l+1
                best_start = l
            need[s[l]]+=1 
            if need[s[l]]>0:
                missing+=1
            l+=1

        return "" if best_len == len(s) + 1 else s[best_start:best_start + best_len]          