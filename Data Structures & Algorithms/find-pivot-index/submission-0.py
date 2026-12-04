class Solution:
    def pivotIndex(self, a: List[int]) -> int:
        total=sum(a)
        left=0
        for i in range(len(a)):
            right=total-left-a[i]
            if left==right:
                return i
            left+=a[i]
        return-1
        