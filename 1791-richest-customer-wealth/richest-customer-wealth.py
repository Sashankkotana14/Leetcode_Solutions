class Solution:
    def maximumWealth(self, accounts):
        wealth=0
        for i in range(0,len(accounts)):
            total=sum(accounts[i])
            wealth=max(total,wealth)
        return wealth    


            



        