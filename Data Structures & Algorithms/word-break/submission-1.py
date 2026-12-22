class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        n = len(s)
        words = set(wordDict) # Time: O(mk)
        max_word_len = max(map(len, wordDict)) # Time: O(m), len is O(1)

        dp = [False] * (n + 1)
        dp[0] = True

        for i in range(1, n + 1): # O(n)
            for j in range(max(0, i - max_word_len), i): # O(k)
                if dp[j] and s[j:i] in words: # O(k) for string slicing
                    dp[i] = True
                    break

        return dp[-1]


# n: length of string, m: number of words in wordDict, k: max word length
# Time: O(mk + nk^2)
# Space: O(n+m)
                    
