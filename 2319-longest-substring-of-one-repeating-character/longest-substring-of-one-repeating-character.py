class Solution:
    def longestRepeating(self, s: str, queryCharacters: str, queryIndices: list[int]) -> list[int]:
        n = len(s)
        chars = list(s)
        
        # 1-indexed segment tree arrays
        size = 4 * n
        max_len = [0] * size
        pref_len = [0] * size
        suff_len = [0] * size
        
        def merge(node: int, l: int, m: int, r: int) -> None:
            left = 2 * node
            right = 2 * node + 1
            
            m_len = max(max_len[left], max_len[right])
            p_len = pref_len[left]
            s_len = suff_len[right]
            
            # Merge across the boundary if adjacent characters match
            if chars[m] == chars[m + 1]:
                m_len = max(m_len, suff_len[left] + pref_len[right])
                if pref_len[left] == m - l + 1:
                    p_len += pref_len[right]
                if suff_len[right] == r - m:
                    s_len += suff_len[left]
                    
            max_len[node] = m_len
            pref_len[node] = p_len
            suff_len[node] = s_len
            
        def build(node: int, l: int, r: int) -> None:
            if l == r:
                max_len[node] = pref_len[node] = suff_len[node] = 1
                return
            m = (l + r) // 2
            build(2 * node, l, m)
            build(2 * node + 1, m + 1, r)
            merge(node, l, m, r)
            
        def update(node: int, l: int, r: int, idx: int) -> None:
            if l == r:
                return
            m = (l + r) // 2
            if idx <= m:
                update(2 * node, l, m, idx)
            else:
                update(2 * node + 1, m + 1, r, idx)
            merge(node, l, m, r)
            
        build(1, 0, n - 1)
        
        res = []
        for ch, idx in zip(queryCharacters, queryIndices):
            if chars[idx] != ch:
                chars[idx] = ch
                update(1, 0, n - 1, idx)
            res.append(max_len[1])
            
        return res