class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        diction = {}
        dictionsorted = set()

        for i in range(len(strs)):
            sortedstring = "".join(sorted(strs[i]))
            if(sortedstring not in dictionsorted):
                diction[sortedstring] = []
                diction[sortedstring].append(strs[i])
                dictionsorted.add(sortedstring)
            else:
                diction[sortedstring].append(strs[i])
        
        return list(diction.values())
        


