def twoSum(nums, target):
        hashtable = dict()
        for i, num in enumerate(nums):
            if target - num in hashtable:
                return [hashtable[target - num], i]
            hashtable[nums[i]] = i
        return []

if '__name__' == '__main__':
      a = [1,2,3,4,5,6,7]
      t = 10
      print(twoSum(a,t))