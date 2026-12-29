class Solution:
    def countGoodSubstrings(self, s: str) -> int:
        count = 0
        left = 0
        seen = {}

        for right in range(len(s)):
            seen[s[right]] = seen.get(s[right], 0) + 1

            if right - left +1 == 3:

                if len(seen) == 3:
                    count += 1

                seen[s[left]] -= 1

                if seen[s[left]] == 0:
                    del seen[s[left]]

                left += 1

        return count
