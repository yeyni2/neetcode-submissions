class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        dc = {}
        ret_lst = []

        for st in strs:
            item = "".join(sorted(st))

            if item not in dc:
                dc[item] = []
            
            dc[item].append(st)

        for k, v in dc.items():
            ret_lst.append(v)
        
        return ret_lst