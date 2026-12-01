class Solution:
    def twoSum(self, a: List[int], target: int) -> List[int]:
        i=0
        j=len(a)-1
        while i<j:
            total=a[i]+a[j]
            if(total==target):
                return [i+1,j+1]
            elif total>target:
                j=j-1;
            else:
                i=i+1