from collections import Counter

class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        # Pass 1: Count occurrences of each string
        counts = Counter(arr)
        
        # Pass 2: Preserve original order and find the kth distinct string
        for s in arr:
            if counts[s] == 1:
                k -= 1
                if k == 0:
                    return s
                    
        return ""