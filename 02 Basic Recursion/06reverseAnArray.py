class Solution:
    def reverseArray(self, arr):
        # code here
        def reverse(arr,i,j):
            if i >= j:
                return
            reverse(arr,i+1,j-1)
            arr[i],arr[j] = arr[j],arr[i]
        
        reverse(arr,0,len(arr)-1)