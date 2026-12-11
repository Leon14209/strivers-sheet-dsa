
#Longest Consecutive Sequence in an ArrayCore
"""MY WAYYYYYY
    def longestConsecutive(self, nums):
        nums=list(sorted(set(nums)))
        j=0
        m=1
        k=1
        while j<=len(nums)-2:
            if nums[j]+1 == nums[j+1]:
                k+=1
            else:
                k=1
            m=max(m,k)       
            j+=1    
        return m """
# ALLLLL AAAAAAAAAAAAAAAIIIIIIIIIIIIIIIIIIIII FROM HERE LEARN AND DO AGAIN
#Longest subarray with sum KCore
"""AI I GET THAT THIS WORKS BUT I DIDNT UNDERSTAND
def longestSubarray(self, arr, t):
    d = {0: -1}
    curr = 0
    maxi = 0

    for i in range(len(arr)):
        curr += arr[i]

        if curr-t in d:
            maxi = max(maxi, i-d[curr-t])

        if curr not in d:
            d[curr] = i

    return maxi"""


#Largest Subarray with Sum 0Core
"""PUT T=0 IN ABOVE ONE
def longestSubarray(arr, t):
    d = {0: -1}
    curr = 0
    maxi = 0

    for i in range(len(arr)):
        curr += arr[i]

        if curr-t in d:
            maxi = max(maxi, i-d[curr-t])

        if curr not in d:
            d[curr] = i

    return maxi"""

#Count subarrays with given sumCore
"""def subarraySum(self, nums, k):
    d = {0: 1}
    curr = 0
    count = 0

    for i in range(len(nums)):
        curr ^= nums[i]

        if curr-k in d:
            count += d[curr-k]

        if curr in d:
            d[curr] += 1
        else:
            d[curr] = 1

    return count"""

#Count subarrays with given xor KPro
"""def subarrayxor( nums, k):
    d = {0: 1}
    curr = 0
    count = 0

    for i in range(len(nums)):
        curr ^= nums[i]

        if curr^k in d:
            count += d[curr^k]

        if curr in d:
            d[curr] += 1
        else:
            d[curr] = 1

    return count"""
