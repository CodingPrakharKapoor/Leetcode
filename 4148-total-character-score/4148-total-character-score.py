class Solution:
    def calculateScore(self, word: str, chars: str, limits: list[int]) -> int:
        ans=0
        freq=Counter(word)
        for i in range(len(chars)):
            ans+=min(freq[chars[i]],limits[i])
        return ans