class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # Hashmap sortedString:[Strings]
        grouped = {}
        for s in strs:
            sortedS = "".join(sorted(s))
            if sortedS in grouped:
                grouped[sortedS].append(s)
            else:
                grouped[sortedS] = [s]
        return list(grouped.values())

