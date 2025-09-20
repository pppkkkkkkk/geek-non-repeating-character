class Solution:
    def nonRepeatingChar(self,s):
        #code here
    
        dict = {}
        
        for i in range(len(s)):
            if s[i] in dict:
                dict[s[i]] = [dict[s[i]][0]+1,i]
            else:
                dict[s[i]] = [1,i]
            
        res = ''
        pos = len(s)
        for char in dict:
            tmp = dict[char]
            if tmp[0] == 1 and tmp[1] < pos :
                res = char
                pos = tmp[1]
        
        if res == '': return '$'
        return res
                