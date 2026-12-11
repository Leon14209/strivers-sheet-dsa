#Majority Element-IICore
"""MY WAY
    def majorityElementTwo(self, nums):
        k=len(nums)//3
        d={}
        l=set()
        for i in (nums):
            if i in d:
                d[i]+=1
            else:
                d[i]=1

            
        for i in nums:
            if d[i]>k:
                l.add(i)
        return list(l)
         
         AI
         def majorityElementTwo(self, nums):
    count1 = 0
    count2 = 0
    ele1 = 0
    ele2 = 0

    for i in nums:
        if count1 == 0 and i != ele2:
            ele1 = i
            count1 = 1

        elif count2 == 0 and i != ele1:
            ele2 = i
            count2 = 1

        elif i == ele1:
            count1 += 1

        elif i == ele2:
            count2 += 1

        else:
            count1 -= 1
            count2 -= 1

    result = []

    count1 = 0
    count2 = 0

    for i in nums:
        if i == ele1:
            count1 += 1
        elif i == ele2:
            count2 += 1

    if count1 > len(nums)//3:
        result.append(ele1)

    if count2 > len(nums)//3:
        result.append(ele2)

    return result
           """


#Find the repeating and missing numberCore
""" MY WAY (SUM OF NUMS AND ITS SQURAES BATTI KUDA FORMULA LA RAYOCHU)
def findMissingRepeatingNumbers(self, nums):
        k=0
        s=0
        l=[]
        n=len(nums)
        for i in (set(nums)):
            k+=i
        a= ((n*(n+1))//2) -k
        for i in nums:
            s+=i
        b= s+a-((n*(n+1))//2)
        l.append(b)
        l.append(a)
        return(l)"""

#Count InversionsPro

"""MY WAY O(N^2) WE CAN USE MERGESORT TO OPTIMIZE IT
 def numberOfInversions(self, nums):
        l=0
        for i in range(len(nums)):
            for j in range(i+1,len(nums)):
                if nums[i]>nums[j]:
                    l+=1
        return l
        
        AI
        def numberOfInversions(self, nums):
    def mergeSort(arr):
        if len(arr) <= 1:
            return 0

        mid = len(arr)//2

        left = arr[:mid]
        right = arr[mid:]

        count = mergeSort(left)
        count += mergeSort(right)

        i = 0
        j = 0
        temp = []

        while i < len(left) and j < len(right):
            if left[i] <= right[j]:
                temp.append(left[i])
                i += 1
            else:
                temp.append(right[j])
                count += len(left)-i
                j += 1

        while i < len(left):
            temp.append(left[i])
            i += 1

        while j < len(right):
            temp.append(right[j])
            j += 1

        arr[:] = temp
        return count

    nums = nums.copy()
    return mergeSort(nums)"""

#Reverse PairsPro
"""AI MERGE SORT WITH A LIL CHANGE
def reversePairs(self, nums):
    def mergeSort(arr):
        if len(arr) <= 1:
            return 0

        mid = len(arr)//2

        left = arr[:mid]
        right = arr[mid:]

        count = mergeSort(left)
        count += mergeSort(right)

        j = 0

        for i in range(len(left)):
            while j < len(right) and left[i] > 2*right[j]:
                j += 1

            count += j

        i = 0
        j = 0
        temp = []

        while i < len(left) and j < len(right):
            if left[i] <= right[j]:
                temp.append(left[i])
                i += 1
            else:
                temp.append(right[j])
                j += 1

        while i < len(left):
            temp.append(left[i])
            i += 1

        while j < len(right):
            temp.append(right[j])
            j += 1

        arr[:] = temp
        return count

    return mergeSort(nums.copy())"""


#Maximum Product Subarray in an ArrayCore
"""MY WAY W AI PS BS CHECK FOR NEGATIVE PRODUCT
 def maxProduct(self, arr):
    maxi = arr[0]
    pre = 1
    suff = 1
    n = len(arr)

    for i in range(n):
        if pre == 0:
            pre = 1

        if suff == 0:
            suff = 1

        pre *= arr[i]
        suff *= arr[n-i-1]

        maxi = max(maxi, pre, suff)

    return maxi"""

#Merge two sorted arrays without extra spaceCore
"""I DID IT MYYYYYYY WAYYYYYY
    def merge(self, nums1, m, nums2, n):
        k=nums1[:m]
        b=nums2
        def merge(left, right):
            i = 0
            j = 0
            temp = []

            while i < len(left) and j < len(right):
                if left[i] <= right[j]:
                    temp.append(left[i])
                    i += 1
                else:
                    temp.append(right[j])
                    j += 1

            while i < len(left):
                temp.append(left[i])
                i += 1

            while j < len(right):
                temp.append(right[j])
                j += 1

            return temp
        c=merge(k,b)
        nums1[:]=c    
        return nums1"""