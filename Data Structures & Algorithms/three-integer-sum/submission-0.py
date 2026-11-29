class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        n = sorted(nums)
        result = []
        for i in range(len(n)-1):
            if i > 0 and n[i] == n[i-1]:
                continue
            j = i + 1
            k = len(n) - 1
            while j<k :
                val = n[j] + n[k]
                if val == - n[i]:
                    result.append([n[i], n[j], n[k]])
                    j += 1
                    k -= 1
                    while j < k and n[j] ==n[j-1]:
                        j += 1
                    while j < k and n[k] == n[k+1]:
                        k -= 1
                elif val > -n[i]:
                    k -= 1
                else:
                    j+= 1
                
        return result




        