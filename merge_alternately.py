class Solution(object):
    def mergeAlternately(self, word1, word2):
       m=len(word1)
       n=len(word2)
       result=""
       i=0
       j=0
       while i<m or j<n:
           if i<m:
               result+=word1[i]
           if j<n:
               result+=word2[j]
           i=i+1
           j=j+1
       return result