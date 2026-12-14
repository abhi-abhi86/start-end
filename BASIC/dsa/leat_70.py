# class Solution:
#
#     def climbStairs(self, n: int) -> int:
#         # Base cases: for 1 step there is 1 way, for 2 steps there are 2 ways
#         if n <= 2:
#             return n
#
#         # Create a list to store the number of ways to reach each step
#         ways = [0] * (n + 1)
#         ways[1] = 1
#         ways[2] = 2
#
#         # Fill in the answers from step 3 up to step n
#         for step in range(3, n + 1):
#             # Ways to reach current step = ways from 1 step below + ways from 2 steps below
#             ways[step] = ways[step - 1] + ways[step - 2]
#
#         return ways[n]



class solution :

    def climb (self, n ):

        step1 = 1
        step2 =1

        for i in range (n -1 ):
            temp = step1
            step1 = step1 + step2
            step2 = temp
        return step1
c = solution ()

print(c.climb(5))
