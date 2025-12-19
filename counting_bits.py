class Solution:
    def countBits(self, n: int):
        ans = []

        for i in range(n + 1):
            binary = bin(i)        # convert to binary string
            ones = binary.count("1")
            ans.append(ones)

        return ans
