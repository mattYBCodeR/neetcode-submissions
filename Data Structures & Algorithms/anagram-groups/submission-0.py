class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        map_sorted_to_unsorted = {}

        if not strs:
            return []

        for s in strs:
            sorted_str = "".join(sorted(s))
            if sorted_str not in map_sorted_to_unsorted:
                map_sorted_to_unsorted[sorted_str] = [s] 
            else:
                map_sorted_to_unsorted[sorted_str].append(s)
        
        
        
        return list(map_sorted_to_unsorted.values())
            
