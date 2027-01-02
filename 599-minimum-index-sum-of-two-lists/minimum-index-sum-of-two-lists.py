class Solution:
    def findRestaurant(self, list1, list2):
        l = []
        r = float('inf')
        for i in range(0, len(list1)):
            for j in range(0, len(list2)):
                if list1[i] == list2[j]:
                    s = i + j
                    if s < r:
                        r = s
                        l = [list1[i]]
                    elif s == r:
                        l.append(list1[i])
        return l   

        