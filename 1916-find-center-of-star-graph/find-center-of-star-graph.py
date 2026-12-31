class Solution(object):
    def findCenter(self, edges):
        for i in edges[0]:
            count=0
            for j in edges:
                if i in j:
                    count+=1
            if count==len(edges):
                return i



        