class Solution:
    def numTeams(self, rating):
        count = 0
        n = len(rating)
        for i in range(n):
            left_small = 0
            left_big =0
            right_small = 0
            right_big =0

            for j in range(i):
                if rating[j] <rating[i]:
                    left_small +=1
                elif rating[j] >rating[i]:
                    left_big += 1

            for j in range(i + 1,n):
                if rating[j] < rating[i]:
                    right_small +=1
                elif rating[j] > rating[i]:
                    right_big += 1

            count +=left_small * right_big
            count += left_big *right_small
        return count
