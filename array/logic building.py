#MOVE ZEROS TO END MY WAY O(N^2)
"""def move(arr):
    k=0
    for i in range(len(arr)):
        if arr[i]==0:
            k+=1
    for j in range(k):
        arr.remove(0)
        arr.append(0)
    return arr    
print(move( [0, 0, 0, 1, 3, -2]))"""


#MOVE ZEROS TO END AI o(N)
"""def move(arr):
    k = 0

    for i in range(len(arr)):
        if arr[i] != 0:
            arr[k] = arr[i]
            k += 1

    for i in range(k, len(arr)):
        arr[i] = 0

    return arr

print(move([0, 1, 4, 0, 5, 2]))"""

#REMOVE DUP MY WAY O(N) AND O(N)
"""def nodup(arr):
    k={}
    for i in range(len(arr)):
        if arr[i] in k:
            arr[i]=None
        else:
            k[arr[i]]=None
    l=[]
    for j in k:
        l.append(j)
    return l +[None]*(len(arr)-len(k))   
print(nodup( [-2, 2, 4, 4, 4, 4, 5, 5]))"""


#REMOVE DUP AI O(N) AND O(1) 
"""def nodup(arr):
    k = 1
    for i in range(1, len(arr)):
        if arr[i] != arr[k-1]:
            arr[k] = arr[i]
            k += 1
    return k"""

#FIND MISSING NO MY WAY O(NLOGN) O(N)

"""def miss(arr):
    k=arr.copy()
    k=sorted(k)
    for i in range(len(arr)):
        if i!=k[i]:
            return i
    return len(arr)    
print(miss([0, 1, 2, 4, 5, 6]))  """ 

#FIND MISSING NO AI O(N) O(1) GENIUS BRO TOT SUM NUNDI SUBTRACT CHEYADAM
"""def miss(arr):
    n = len(arr)
    total = n*(n+1)//2
    s = sum(arr)
    return total-s

print(miss([0,1,2,4,5,6]))"""

#UNION OF SORTED ARRAYS MY WAY 
"""Let n and m be the lengths of the two arrays.
- Combining → O(n+m)
- Set conversion → O(n+m) on average
- Sorting → O((n+m) log(n+m))
- Space → O(n+m)"""
"""def union(nums1, nums2):
    k = nums1 + nums2
    k = list(set(k))
    k.sort()
    return k

print(union([1,2,3,4,5], [1,2,7]))"""

#UNION OF  ARRAYS AI O(M+N) O(M+N) MERGE STEP WITH MODIFICATIONS
"""def union(nums1, nums2):
    i = 0
    j = 0
    k = []

    while i < len(nums1) and j < len(nums2):
        if nums1[i] < nums2[j]:
            if not k or k[-1] != nums1[i]:
                k.append(nums1[i])
            i += 1

        elif nums1[i] > nums2[j]:
            if not k or k[-1] != nums2[j]:
                k.append(nums2[j])
            j += 1

        else:
            if not k or k[-1] != nums1[i]:
                k.append(nums1[i])
            i += 1
            j += 1

    while i < len(nums1):
        if not k or k[-1] != nums1[i]:
            k.append(nums1[i])
        i += 1

    while j < len(nums2):
        if not k or k[-1] != nums2[j]:
            k.append(nums2[j])
        j += 1

    return k
"""

#INTERSECTION OF ARRAYS MY WAY
"""def INS(num1, num2):
    k = {}
    l = []

    if len(num1) > len(num2):
        small = num2
        big = num1
    else:
        small = num1
        big = num2

    for i in small:
        if i in k:
            k[i] += 1
        else:
            k[i] = 1

    for i in big:
        if i in k and k[i] > 0:
            l.append(i)
            k[i] -= 1

    return l

print(INS([1, 2, 2, 3, 5], [1, 2, 7]))"""

#INTERSECTION OF ARRAYS AI MERGE SORT WAY
"""def INS(num1, num2):
    i = 0
    j = 0
    l = []

    while i < len(num1) and j < len(num2):
        if num1[i] < num2[j]:
            i += 1
        elif num1[i] > num2[j]:
            j += 1
        else:
            l.append(num1[i])
            i += 1
            j += 1

    return l

print(INS([1, 2, 2, 3, 5], [1, 2, 7]))"""


