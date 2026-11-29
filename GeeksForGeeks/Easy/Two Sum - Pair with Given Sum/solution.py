class Solution:
	def twoSum(self, arr, target):
		# code here
		freq = {}
		
		for num in arr:
		    freq[num] = freq.get(num, 0) + 1
		
		for num in arr:
		    diff = target - num
		    if diff in freq:
		        if diff != num or freq[diff] > 1: 
		            return True
		    
	    return False