class Solution:
    def kthSmallest(self, matrix: list[list[int]], k: int) -> int:
        l=[]
    
        for i in range(0,len(matrix)):
            for j in range(0,len(matrix[i])):
                l.append(matrix[i][j])
        l.sort()
        return l[k-1]        

              
            



                      