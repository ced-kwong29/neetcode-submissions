class Solution:
    def minWindow(self, s: str, t: str) -> str:
        left, right = 0, 0
        minLength = float("inf")

        freq, seen = Counter(t), defaultdict(int)
        need, have = len(freq), 0

        l = 0
        for r in range(len(s)):
            seen[s[r]] += 1
            if freq.get(s[r]) and freq[s[r]] == seen[s[r]]:
                have += 1

            while have >= need:
                currLength = r - l + 1
                if currLength < minLength:
                    minLength = currLength
                    left, right = l, r
                
                if freq.get(s[l]) and freq[s[l]] == seen[s[l]]:
                    have -= 1
                
                seen[s[l]] -= 1
                l += 1
        
        return s[left:right + 1] if minLength != float("inf") else ""