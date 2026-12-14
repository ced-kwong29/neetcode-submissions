class Solution:
    def countSubstrings(self, s: str) -> int:
        end = len(s)
        def expand(left, right):
            count = 0
            while 0 <= left and right <= end - 1 and s[left] == s[right]:
                count += 1
                left -= 1
                right += 1

            return count

        count = 0
        for i in range(end):
            count += expand(i, i) + expand(i - 1, i)
        
        return count
