class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        dc = {}
        ret_lst = []

        for st in strs:
            item = "".join(sorted(st))

            if item not in dc:
                dc[item] = []
            
            dc[item].append(st)

        return list(dc.values()) 