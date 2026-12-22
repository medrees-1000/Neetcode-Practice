class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        from collections import Counter

        counts = Counter(nums)

        top_k = counts.most_common(k)

        return [num for num, _ in top_k]