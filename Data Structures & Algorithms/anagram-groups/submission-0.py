class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        dict_={}

        for str_ in strs:
            count=[0]*26
            for c in str_:
                count[ord(c)-ord("a")]+=1
            key=tuple(count)
            if key not in dict_:
                dict_[key]=[]
            dict_[key].append(str_)
        
        return list(dict_.values())
