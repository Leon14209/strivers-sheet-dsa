#Majority Element-ICore

"""MY WAY
def majorityele1(arr):
    k={}
    for i in arr:
        if i in k:
            k[i]+=1
        else:
            k[i]=1
    maxfreq = 0
    maxkey = None

    for i in k:
        if k[i] > maxfreq:
            maxfreq = k[i]
            maxkey = i

    return(maxkey)
print(majorityele1([7, 0, 0, 1, 7, 7,2, 7, 7]))

OPTIMIZED WAY
def majorityele(arr):
    count = 0
    candidate = None

    for i in arr:
        if count == 0:
            candidate = i

        if i == candidate:
            count += 1
        else:
            count -= 1

    return candidate

print(majorityele([7, 0, 0, 1, 7, 7, 2,2,2,2,2,2,2, 7, 7]))
"""

#Leaders in an ArrayCore

"""MY WAY DOENT WORK FOR DUPLICATES
def leader(arr):
    r=[]
    for i in range(len(arr)):
        if max(arr[i:])==arr[i]:
            r.append(arr[i])
    return(r)        
print(leader([-3, 4, 5, 1, -4, -5]))

OPTIMIZED WAY
def leader(arr):
    r = []
    maxi = float('-inf')

    for i in range(len(arr)-1, -1, -1):
        if arr[i] > maxi:
            r.append(arr[i])
            maxi = arr[i]

    return r[::-1]

print(leader([-3, 4, 5, 1, -4, -5]))"""



#Rearrange array elements by signCore

"""MY WAY O(N) O(N)
    a=[]
    b=[]
    r=[]
    for i in ((arr)):
        if i>0:
            a.append(i)
        else:
            b.append(i)    
    for i in range(len(arr)):
        if i%2==0:
            r.append(a[i//2])
        else:
            r.append(b[i//2])    

    return(r)  
    
    AI o(N) O(N) BUT ONLY 1 LIST
    
    def rearrange(arr):
    r = [0]*len(arr)
    p = 0
    n = 1

    for i in arr:
        if i > 0:
            r[p] = i
            p += 2
        else:
            r[n] = i
            n += 2

    return r

print(rearrange([3, 1, -2, -5, 2, -4]))"""



#Print the matrix in spiral mannerCore



#Pascal's Triangle ICore

"""AI ITS BASICALLY BINOMIAL COEFF N-1cR-1 AT POSITION [N][R]
def pascal(r, c):
    n = r-1
    k = c-1

    ans = 1
    for i in range(1, k+1):
        ans = ans * (n-i+1) // i

    return ans

print(pascal(5, 3)) """
#Pascal's Triangle IICore
"""AI GIVE THE WHOLE ROW GENIUS!!!!!!!!!!!!!
def pascal(r):
    n = r-1
    ans = 1
    row = [1]

    for i in range(1, r):
        ans = ans * (n-i+1) // i
        row.append(ans)

    return row"""

#Pascal's Triangle IIICore

"""AI 
def pascal(n):
    triangle = []
    for r in range(1, n+1):
        row = [1]
        ans = 1
        for i in range(1, r):
            ans = ans * (r-i) // i
            row.append(ans)

        triangle.append(row)

    return triangle
print(pascal(4))"""

#Rotate matrix by 90 degreesCore

"""def ROTATE(matrix):
    n = len(matrix)

    # Transpose
    for i in range(n):
        for j in range(i+1, n):
            matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]

    # Reverse each row
    for i in range(n):
        matrix[i] = matrix[i][::-1]"""

#Set Matrix ZeroesCore


#Two SumBasic

"""meee
def two(arr,t):
    for i in range(len(arr)):
        for j in range(len(arr)):
            if arr[i]+arr[j]==t:
                return [i,j]
    return False        
print(two([1, 3, 5, -7, 1, -3], t = 7))  

AI WAYY TOTALLY GENIUSS 
def twosum(arr, target):
    k = {}

    for i in range(len(arr)):
        need = target - arr[i]

        if need in k:
            return [k[need], i]

        k[arr[i]] = i"""

#3 SumCore

"""MY WAY 3SUM WITH TWOSUM IT IS MOSTLY SAME AS BEST APPROACH o(N**2)
   def three(arr,t):
    seen=set()
    l=0
    o=[]
    for j in range(len(arr)):
        r=t-arr[l]
        k = {}

        for i in range(j+1,len(arr)):
            need = r - arr[i]

            if need in k:
               if tuple(sorted([arr[l], need,arr[i]])) not in seen:
                   seen.add(tuple(sorted([arr[l], need,arr[i]])))
                   o.append(sorted([arr[l],need, arr[i]]))

            k[arr[i]] = i
        l+=1
    return o
print(three([-2,-2,-3,5,5,5],0))   


TWO POINTER METHOD BEST APPROACH
def three(arr, t):
    arr.sort()
    o = []

    for j in range(len(arr)):
        if j > 0 and arr[j] == arr[j-1]:
            continue

        left = j+1
        right = len(arr)-1

        while left < right:
            s = arr[j] + arr[left] + arr[right]

            if s == t:
                o.append([arr[j], arr[left], arr[right]])
                left += 1
                right -= 1

                while left < right and arr[left] == arr[left-1]:
                    left += 1

                while left < right and arr[right] == arr[right+1]:
                    right -= 1

            elif s < t:
                left += 1
            else:
                right -= 1

    return o  """






#4 SumPro
"""MY WAY RATHER THAN THE TWO LOOP TWO POINTER METHOD
    o = []
    seen = set()

    for j in range(len(arr)):
        b = t - arr[j]

        for l in range(j+1, len(arr)):
            r = b - arr[l]
            k = {}

            for i in range(l+1, len(arr)):
                need = r - arr[i]

                if need in k:
                    quad = tuple(sorted([arr[j], arr[l], need, arr[i]]))

                    if quad not in seen:
                        seen.add(quad)
                        o.append(list(quad))

                k[arr[i]] = i

    return o"""




#Sort an array of 0's 1's and 2'sCore

"""meeee 3 ppointer solution anta mari chudali
  arr.sort() """

#Kadane's AlgorithmCore
"""AI
def kadane(arr):
    maxi = arr[0]
    curr = 0

    for i in arr:
        curr += i

        maxi = max(maxi, curr)

        if curr < 0:
            curr = 0

    return maxi"""

#Next PermutationCore
"""AI READ TS AGAIN
def nextPermutation(arr):
    n = len(arr)
    i = n-2

    # Step 1: Find breakpoint
    while i >= 0 and arr[i] >= arr[i+1]:
        i -= 1

    if i >= 0:
        # Step 2: Find next bigger element
        j = n-1

        while arr[j] <= arr[i]:
            j -= 1

        arr[i], arr[j] = arr[j], arr[i]

    # Step 3: Reverse remaining elements
    arr[i+1:] = arr[i+1:][::-1]

    return arr"""