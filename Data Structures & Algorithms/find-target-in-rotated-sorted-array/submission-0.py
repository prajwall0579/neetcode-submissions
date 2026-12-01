class Solution:
    def search(self, a: List[int], target: int) -> int:
        i=0
        j=len(a)-1
        while(i<=j):
            mid=i+(j-i)//2

            if(a[mid]==target):
                return mid
            
            if a[i]<=a[mid]:
                if a[i]<=target<a[mid]:
                    j=mid-1
                else:
                    i=mid+1
            
            else:
                if a[mid]<target<=a[j]:
                    i=mid+1
                else:
                    j=mid-1
        return -1
        

        