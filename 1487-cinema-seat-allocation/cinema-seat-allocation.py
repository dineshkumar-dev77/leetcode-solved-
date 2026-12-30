from collections import defaultdict

class Solution:
    def maxNumberOfFamilies(self, n: int, reservedSeats: list[list[int]]) -> int:
        # Bitmasks for the three valid 4-seat blocks
        LEFT  = (1 << 2) | (1 << 3) | (1 << 4) | (1 << 5)
        MID   = (1 << 4) | (1 << 5) | (1 << 6) | (1 << 7)
        RIGHT = (1 << 6) | (1 << 7) | (1 << 8) | (1 << 9)
        
        rows = defaultdict(int)
        for r, c in reservedSeats:
            if 2 <= c <= 9:
                rows[r] |= (1 << c)
                
        # Every row without reservations in seats 2..9 fits 2 groups
        total = 2 * (n - len(rows))
        
        # Each affected row fits 1 group if any valid block is free
        for mask in rows.values():
            if (mask & LEFT) == 0 or (mask & MID) == 0 or (mask & RIGHT) == 0:
                total += 1
                
        return total