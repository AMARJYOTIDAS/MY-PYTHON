# def solve(X, A):
#     if X in A:
#         return "YES"
#     print("X is not in A")
#     return "NO"
# solve(3,[1,3,5,4,2])
class Solution:
    def solve(self, X, A):
        if X in A:
            return "YES"
        print("X is not in A")
        return "NO"

s = Solution()
print(s.solve(3,[1,3,5,4,2]))
print(s.solve(0,[1,1,2,3,6,8,2]))