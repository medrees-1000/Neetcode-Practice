from collections import defaultdict
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        if not strs:
            return []
        labels = defaultdict(list)

        for word in strs:
            key = "".join(sorted(word))
            labels[key].append(word)
        return list(labels.values())


        