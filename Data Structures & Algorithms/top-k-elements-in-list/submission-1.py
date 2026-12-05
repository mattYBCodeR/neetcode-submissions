import heapq

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        map = {}
        buckets = [[] for i in range(len(nums) + 1)]
        res = []

    # make frequency map 
        for n in nums:
            map[n] = map.get(n, 0) + 1
        
        for key, v in map.items():
            buckets[v].append(key)

        for i in range(len(buckets) -1, 0, -1):
            if buckets[i] == []:
                continue

            for num in buckets[i]:
                res.append(num)
                if len(res) == k:
                    return res

        return res
        
            


        